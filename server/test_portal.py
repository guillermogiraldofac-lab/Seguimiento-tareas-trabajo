import copy,json,tempfile,unittest
from pathlib import Path
from portal import can_read,mutate,mobile_password,password_hash,portal_snapshot,provision_accounts
from engine import Store
from test_engine import state,task,person

class PortalTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.store=Store(Path(self.tmp.name)/'db.sqlite3');self.s=state();self.s['officeSettings']['notificationsEnabled']=False
        for i,p in enumerate(self.s['people'],1):p['whatsapp']='+57300000000'+str(i)
        self.s['people'].append(person('ID-02','ID','member'));self.s['people'][-1]['whatsapp']='+573000000006'
        self.s['people'].append({'id':'IC-02','name':'','board':'IC','role':'member','active':True})
        self.s['tasks']=[task('ID-A'),task('ID-B'),task('IC-A','IC'),task('JC-A','JC'),task('GEN-A','GEN')]
        self.s['tasks'][0]['assigneeIds']=['ID-02'];self.s['tasks'][2]['participantIds']=['ID-02']
        self.store.save(self.s,0,migration=True);self.head={'username':'id-01@example.invalid','role':'head','board':'ID','person_id':'ID-01'};self.member={'username':'id-02@example.invalid','role':'member','board':'ID','person_id':'ID-02'}
    def tearDown(self):self.tmp.cleanup()
    def test_colombian_password_normalization(self):
        self.assertEqual(mobile_password('+57 300 000 0001'),'3000000001');self.assertEqual(mobile_password('3000000001'),'3000000001')
        for v in ['123','+12025550101','5730000000019']:
            with self.assertRaises(ValueError):mobile_password(v)
    def test_accounts_only_complete_and_hash_not_plaintext(self):
        r=provision_accounts(self.store);self.assertEqual(len(r['enabled']),6);self.assertEqual(r['pending'][0]['personId'],'IC-02')
        with self.store.connect() as c:u=c.execute("SELECT * FROM users WHERE person_id='ID-01'").fetchone()
        self.assertEqual(u['username'],'id-01@example.invalid');self.assertEqual(u['password_hash'],password_hash('3000000002',u['salt']));self.assertNotEqual(u['password_hash'],'3000000002')
    def test_repeat_provision_preserves_changed_password(self):
        provision_accounts(self.store)
        with self.store.connect() as c:c.execute("UPDATE users SET password_hash='changed' WHERE person_id='ID-01'")
        provision_accounts(self.store)
        with self.store.connect() as c:self.assertEqual(c.execute("SELECT password_hash FROM users WHERE person_id='ID-01'").fetchone()[0],'changed')
    def test_phone_change_invalidates_old_sessions(self):
        provision_accounts(self.store)
        with self.store.connect() as c:c.execute("INSERT INTO sessions VALUES('test','id-01@example.invalid',99999999999)")
        s,rev=self.store.get();s['people'][1]['whatsapp']='+573000000099';self.store.save(s,rev);provision_accounts(self.store)
        with self.store.connect() as c:self.assertEqual(c.execute('SELECT COUNT(*) FROM sessions').fetchone()[0],0)
    def test_duplicate_email_disables_ambiguous_accounts(self):
        provision_accounts(self.store);s,rev=self.store.get();s['people'][0]['email']=s['people'][1]['email'];self.store.save(s,rev);r=provision_accounts(self.store);self.assertEqual(len(r['pending']),3)
        with self.store.connect() as c:self.assertEqual(c.execute("SELECT COUNT(*) FROM users WHERE person_id IN ('IC-01','ID-01') AND active=1").fetchone()[0],0)
    def test_head_scope_is_only_area_plus_general(self):self.assertEqual([t['id'] for t in portal_snapshot(self.store,self.head)['tasks']],['ID-A','ID-B','GEN-A'])
    def test_member_scope_ignores_cross_area_assignment(self):self.assertEqual([t['id'] for t in portal_snapshot(self.store,self.member)['tasks']],['ID-A'])
    def test_general_member_requires_assignment_or_all_staff(self):
        t=task('GEN-T','GEN');self.assertFalse(can_read(self.member,t));t['assigneeIds']=['ID-02'];self.assertTrue(can_read(self.member,t));t['board']='JC';self.assertFalse(can_read(self.member,t))
    def test_snapshot_never_contains_private_contacts_or_other_tasks(self):
        v=portal_snapshot(self.store,self.member);text=json.dumps(v);self.assertNotIn('JC-A',text);self.assertNotIn('IC-A',text);self.assertNotIn('people',v);self.assertNotIn('officeSettings',v)
    def test_progress_roundtrip_preserves_original_and_records_actor(self):
        r=mutate(self.store,self.member,{'revision':1,'taskId':'ID-A','action':'progress','percent':45,'text':'Resultado validado','next':'Continuar revisión','status':'En proceso'})
        t=r['tasks'][0];self.assertEqual(t['reported'],45);self.assertEqual(t['updates'][0]['delta'],25);self.assertEqual(t['updates'][0]['actor'],'ID-02');self.assertEqual(t['original'],'2026-12-26');self.assertTrue(t['executionStartedOn'])
    def test_foreign_task_update_rejected_without_side_effects(self):
        for id in ['IC-A','JC-A','ID-B']:
            with self.assertRaises(PermissionError):mutate(self.store,self.member,{'revision':1,'taskId':id,'action':'ack'})
        self.assertEqual(self.store.get()[1],1)
    def test_cannot_complete_or_override_fields_in_progress(self):
        p={'revision':1,'taskId':'ID-A','action':'progress','percent':100,'text':'Resultado','next':'Revisar','status':'Completada','board':'JC','due':'2099-01-01'}
        with self.assertRaises(ValueError):mutate(self.store,self.member,p)
        self.assertEqual(self.store.get()[1],1)
    def test_date_request_retains_current_and_original(self):
        p={'revision':1,'taskId':'ID-A','action':'date','proposed':'2027-01-15',**{k:'Detalle' for k in ['reason','justification','observation','impact','corrective']}}
        t=mutate(self.store,self.member,p)['tasks'][0];self.assertEqual(t['due'],'2026-12-26');self.assertEqual(t['dateRequests'][0]['status'],'Pendiente');self.assertEqual(t['reprogrammed'],2)
    def test_unconfirmed_activity_needs_explicit_validation(self):
        s,rev=self.store.get();s['tasks'][0]['status']='Por confirmar';self.store.save(s,rev)
        with self.assertRaises(ValueError):mutate(self.store,self.member,{'revision':2,'taskId':'ID-A','action':'progress','percent':10,'text':'Resultado','next':'Continuar'})
    def test_revision_conflict_preserves_task(self):
        with self.assertRaises(RuntimeError):mutate(self.store,self.member,{'revision':0,'taskId':'ID-A','action':'ack'})
    def test_closure_requires_approved_evidence(self):
        with self.assertRaises(ValueError):mutate(self.store,self.member,{'revision':1,'taskId':'ID-A','action':'closure','result':'Final','evidence':'https://example.invalid/final'})
    def test_comment_is_visible_in_central_state(self):
        mutate(self.store,self.member,{'revision':1,'taskId':'ID-A','action':'comment','message':'Necesito una decisión','kind':'question'})
        s,_=self.store.get();c=s['tasks'][0]['comments'][0];self.assertEqual(c['authorId'],'ID-02');self.assertEqual(c['kind'],'question')
if __name__=='__main__':unittest.main()
