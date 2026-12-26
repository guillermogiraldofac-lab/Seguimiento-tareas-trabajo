import copy,datetime as dt,json,tempfile,unittest
from pathlib import Path
from engine import Store,Providers,actors,settings
from app import scoped,merge_update

class FakeProviders(Providers):
    def __init__(self):super().__init__({'OFFICE_PUBLIC_URL':'https://example.invalid'});self.sent=[]
    def status(self,sender='personal'):return {'email':True,'whatsapp':True,'emailProvider':'test','publicUrl':'https://example.invalid'}
    def send_email(self,p,subject,body,sender):self.sent.append(('email',p,subject,body));return 'Aceptada por proveedor','test-email'
    def send_whatsapp(self,p,subject,body):self.sent.append(('whatsapp',p,subject,body));return 'Aceptada por proveedor','test-wa'
def person(id,board,role='head'):return {'id':id,'board':board,'role':role,'name':id+' Ejemplo','email':id.lower()+'@example.invalid','whatsapp':'+12025550101','active':True,'whatsappConsent':True}
def task(id='ID-A',board='ID',due='2026-12-26',status='Pendiente'):
    return {'id':id,'board':board,'area':board,'title':'Actividad de prueba '+id,'responsible':'Responsable de ejemplo','status':status,'priority':'Alta','assignedOn':'2026-12-12','due':due,'original':due,'dateVersion':1,'reprogrammed':2,'assigneeIds':[],'participantIds':[],'comments':[],'reported':20,'updates':[],'history':[],'checks':[],'dateRequests':[]}
def state():return {'schema':2,'tasks':[task()],'people':[person('IC-01','IC'),person('ID-01','ID'),person('GT-01','GT'),person('SP-01','SP'),person('SUP','JC','supervisor')],'mits':[],'notifications':[],'officeSettings':{'notificationsEnabled':True,'daysBefore':5,'dailyHour':'08:00','weeklyDay':1,'timezone':'UTC','channels':['email','whatsapp'],'includeSupervisor':True,'sender':'personal','whatsappMode':'api','emailMode':'server','senderEmail':'owner@example.invalid'}}
NOW=dt.datetime(2026,12,21,9,tzinfo=dt.timezone.utc)
class EngineTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.providers=FakeProviders();self.store=Store(Path(self.tmp.name)/'office.sqlite3',self.providers)
    def tearDown(self):self.tmp.cleanup()
    def seed(self,s=None):s=s or state();self.store.save(s,0,migration=True);return s
    def test_minimum_five_days(self):
        s=state();s['officeSettings']['daysBefore']=4
        with self.assertRaises(ValueError):settings(s)
    def test_weekly_only_monday_and_stale_queue_cannot_send_on_tuesday(self):
        s=self.seed();self.store.schedule(NOW)
        with self.store.connect() as c:job=dict(c.execute("SELECT * FROM outbox WHERE event='weekly' LIMIT 1").fetchone())
        tuesday=NOW+dt.timedelta(days=1)
        self.assertIsNotNone(self.store.render(s,job,tuesday)[3])
        other=Store(Path(self.tmp.name)/'tuesday.sqlite3',self.providers);other.save(s,0,migration=True);other.schedule(tuesday)
        self.assertFalse(any(j['event']=='weekly' for j in other.jobs()))
    def test_initial_migration_does_not_notify_historical_assignments(self):self.seed();self.assertEqual(self.store.jobs(),[])
    def test_schedule_is_idempotent_daily_and_weekly(self):
        self.seed();self.store.schedule(NOW);self.store.schedule(NOW)
        with self.store.connect() as c:
            n=c.execute('SELECT COUNT(*) FROM outbox').fetchone()[0];keys=c.execute('SELECT COUNT(DISTINCT dedupe) FROM outbox').fetchone()[0]
        self.assertEqual(n,keys);self.assertTrue(any(j['event']=='daily' for j in self.store.jobs()))
    def test_pre_warning_at_five_not_six(self):
        s=state();s['tasks']=[task(due='2026-12-27')];self.seed(s);self.store.schedule(NOW);self.assertFalse(any(j['event']=='daily' for j in self.store.jobs()))
        s['tasks'][0]['due']='2026-12-26';self.store.save(s,1);self.store.schedule(NOW);self.assertTrue(any(j['event']=='daily' for j in self.store.jobs()))
    def test_message_has_age_priority_deadline_and_moves(self):
        s=self.seed();self.store.schedule(NOW)
        job=next(j for j in self.store.jobs() if j['event']=='daily' and j['person_id']=='ID-01')
        with self.store.connect() as c:row=dict(c.execute('SELECT * FROM outbox WHERE id=?',(job['id'],)).fetchone())
        p,title,body,reason=self.store.render(s,row,NOW)
        self.assertIsNone(reason);self.assertIn('hace 9 días',body);self.assertIn('Prioridad: Alta',body);self.assertIn('Movimientos aprobados de plazo: 2',body);self.assertIn('vence en 5 días',body)
    def test_private_chief_task_only_owner(self):
        s=state();private=task('JC-A','JC');s['tasks']=[private];self.seed(s);self.assertEqual([p['id'] for p in actors(s,private)],['SUP']);self.store.schedule(NOW)
        self.assertFalse(any(j['event']=='daily' and j['person_id']!='SUP' for j in self.store.jobs()))
    def test_cross_area_assignment_cannot_leak_in_notifications(self):
        s=state();s['tasks'][0]['assigneeIds']=['IC-01'];self.assertNotIn('IC-01',[p['id'] for p in actors(s,s['tasks'][0])])
    def test_general_assignment_one_group_email(self):
        s=self.seed();s['tasks'].append(task('GEN-A','GEN'));self.store.save(s,1)
        assigned=[j for j in self.store.jobs() if j['event']=='assigned' and j['channel']=='email'];self.assertEqual(len(assigned),1);self.assertEqual(assigned[0]['person_id'],'AREA_HEADS')
        with self.store.connect() as c:row=dict(c.execute('SELECT * FROM outbox WHERE id=?',(assigned[0]['id'],)).fetchone())
        p,title,body,reason=self.store.render(s,row,NOW);self.assertIsNone(reason);self.assertEqual(len(p['recipients']),4);self.assertEqual(p['cc'],['sup@example.invalid'])
    def test_disabled_and_missing_contacts_never_fake_send(self):
        s=state();s['officeSettings']['notificationsEnabled']=False;self.seed(s);s['tasks'].append(task('ID-B'));self.store.save(s,1);self.store.dispatch(now=NOW)
        self.assertEqual(self.providers.sent,[]);self.assertTrue(all(j['status']=='Pendiente de configuración' for j in self.store.jobs()))
    def test_native_whatsapp_is_ready_not_sent(self):
        s=state();s['officeSettings']['whatsappMode']='app';self.seed(s);s['tasks'].append(task('ID-B'));self.store.save(s,1);self.store.dispatch(now=NOW)
        self.assertTrue(any(j['status']=='Lista para WhatsApp' for j in self.store.jobs()));self.assertFalse(any(x[0]=='whatsapp' for x in self.providers.sent))
    def test_gaby_claim_and_reservation_deduplicate(self):
        s=state();s['officeSettings'].update(emailMode='gaby',whatsappMode='app');self.seed(s);s['tasks'].append(task('ID-B'));self.store.save(s,1)
        # Usar la fecha real del proceso para reservas: los avisos de asignación no dependen del corte.
        jobs=self.store.agent_claim(task_id='ID-B');self.assertTrue(jobs);self.assertEqual(self.store.agent_claim(task_id='ID-B'),[]);self.assertEqual(self.providers.sent,[])
        s,rev=self.store.get();s['officeSettings']['notificationsEnabled']=False;self.store.save(s,rev);self.assertEqual(self.store.agent_claim(),[])
    def test_closing_after_enqueue_cancels_assignment(self):
        s=self.seed();s['tasks'].append(task('ID-B'));self.store.save(s,1);s['tasks'][-1]['status']='Completada';self.store.save(s,2);self.store.dispatch(now=NOW)
        self.assertEqual(self.providers.sent,[]);self.assertTrue(all(j['status']=='Cancelada' for j in self.store.jobs()))
    def test_revision_conflict_preserves_data(self):
        self.seed()
        with self.assertRaises(RuntimeError):self.store.save(state(),0)
        self.assertEqual(self.store.get()[1],1)
    def test_original_date_is_immutable(self):
        s=self.seed();s['tasks'][0]['original']='2026-12-30'
        with self.assertRaises(ValueError):self.store.save(s,1)
    def test_head_cannot_read_chief_or_approve_closure(self):
        s=state();s['tasks'].append(task('JC-A','JC'));u={'username':'jefe','role':'head','board':'ID','person_id':'ID-01'}
        v=scoped(s,u);self.assertEqual([t['id'] for t in v['tasks']],['ID-A']);v['tasks'][0]['status']='Completada'
        with self.assertRaises(PermissionError):merge_update(s,v,u)
    def test_reservation_recheck_stops_closed_task(self):
        s=state();s['officeSettings'].update(emailMode='gaby',whatsappMode='app');self.seed(s);s['tasks'].append(task('ID-B'));self.store.save(s,1);jobs=self.store.agent_claim('ID-B');self.assertTrue(jobs)
        s,rev=self.store.get();s['tasks'][-1]['status']='Completada';self.store.save(s,rev);self.assertTrue(self.store.agent_check(jobs[0]['id'])['cancelled'])
if __name__=='__main__':unittest.main()
