"""Persistencia y avisos. Biblioteca estándar; no incorpora credenciales."""
from __future__ import annotations
import copy,datetime as dt,email.message,hashlib,json,os,re,smtplib,socket,sqlite3,ssl,threading,time,urllib.error,urllib.parse,urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

BOARDS={'IC':'Ingeniería Concurrente','ID':'Investigación y Desarrollo','GT':'Gestión Tecnológica','SP':'Sección Planeación','GEN':'Tareas generales','JC':'Jefe del Centro'}
CLOSED={'Completada','Cancelada','Por confirmar'}
PRIORITY={'Crítica':0,'Alta':1,'Media':2,'Baja':3}
def utcnow():return dt.datetime.now(dt.timezone.utc)
def stamp():return utcnow().isoformat()
def civil(value):return dt.date.fromisoformat(value)
def active(t):return not t.get('excluded') and t.get('status') not in CLOSED
def age(t,today):return max(0,(today-civil(t['assignedOn'])).days) if t.get('assignedOn') else None
def settings(s):
    cfg={'notificationsEnabled':False,'daysBefore':5,'dailyHour':'08:00','weeklyDay':1,'timezone':'UTC','channels':['email','whatsapp'],'includeSupervisor':True,'sender':'office','weeklyIncludeEmpty':True,'whatsappMode':'app','emailMode':'server','generalEmailTogether':True}
    cfg.update(s.get('officeSettings') or {})
    if not isinstance(cfg['daysBefore'],int) or not 5<=cfg['daysBefore']<=60:raise ValueError('El preaviso debe ser de al menos 5 días y como máximo 60.')
    if not re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d',cfg['dailyHour']):raise ValueError('Hora inválida.')
    if cfg['weeklyDay'] not in range(1,8):raise ValueError('Día semanal inválido.')
    ZoneInfo(cfg['timezone'])
    if not set(cfg['channels'])<={'email','whatsapp'}:raise ValueError('Canal inválido.')
    return cfg
def ready_people(s):return [p for p in s.get('people',[]) if p.get('active',True) and str(p.get('name','')).strip()]
def actors(s,t):
    people=ready_people(s)
    if (t.get('board') or t.get('area'))=='JC':return [p for p in people if p['id']=='SUP']
    if (t.get('board') or t.get('area'))=='GEN':return [p for p in people if p.get('role')=='head' or settings(s)['includeSupervisor'] and p['id']=='SUP']
    ids=set(t.get('assigneeIds',[])+t.get('participantIds',[]))
    ids.update(p['id'] for p in people if p.get('role')=='head' and p.get('board')==(t.get('board') or t.get('area')))
    if settings(s)['includeSupervisor']:ids.add('SUP')
    if t.get('board')=='GEN' and t.get('audience')=='all_staff':ids.update(p['id'] for p in people)
    return [p for p in people if p['id'] in ids and (p['id']=='SUP' or p.get('board')==(t.get('board') or t.get('area')))]
def scope_for(s,p):return [t for t in s.get('tasks',[]) if active(t) and any(a['id']==p['id'] for a in actors(s,t))]
def task_text(t,today):
    elapsed=age(t,today);a=t.get('assignedOn') or 'sin fecha registrada'
    remaining=(civil(t['due'])-today).days if t.get('due') else None
    due_label='sin plazo' if remaining is None else 'vencida hace '+str(-remaining)+' días' if remaining<0 else 'vence hoy' if remaining==0 else 'vence en '+str(remaining)+' días'
    return (f"{t['id']} · {t['title']}\nDependencia: {BOARDS.get(t.get('board'),t.get('board',''))}\n"
      f"Responsable: {t.get('responsible') or 'por asignar'} | Prioridad: {t.get('priority') or 'sin priorizar'}\n"
      f"Asignada: {a}"+(f" (hace {elapsed} días)" if elapsed is not None else '')+
      f"\nPlazo vigente: {t.get('due') or 'por definir'} | Original: {t.get('original') or 'sin registrar'}\n"
      f"Situación: {due_label} | Movimientos aprobados de plazo: {t.get('reprogrammed',0)}\nEstado: {t.get('status')} | Avance: "+
      (str(t['reported'])+' %' if isinstance(t.get('reported'),(int,float)) else 'sin reporte')+
      f"\nRecibido: {'confirmado' if t.get('acknowledgedAt') else 'pendiente de confirmar'}\nPróxima acción: {t.get('nextAction') or 'por registrar'}")
def sorted_tasks(tasks):return sorted(tasks,key=lambda t:(PRIORITY.get(t.get('priority'),9),t.get('due') or '9999',t['title']))

class DeliveryError(Exception):
    def __init__(self,message,kind='permanent'):super().__init__(message);self.kind=kind
class Providers:
    def __init__(self,env=None):self.env=env if env is not None else os.environ;self.token_cache={}
    def get(self,key,default=''):return self.env.get(key,default)
    def status(self,sender='office'):
        p='MAIL_'+sender.upper()+'_';provider=self.get(p+'PROVIDER')
        if provider=='smtp':email_ok=all(self.get(p+k) for k in ['HOST','PORT','FROM','USER','PASSWORD'])
        elif provider=='graph':email_ok=all(self.get(p+k) for k in ['TENANT_ID','CLIENT_ID','CLIENT_SECRET','FROM'])
        else:email_ok=False
        wa_ok=all(self.get(k) for k in ['WHATSAPP_TOKEN','WHATSAPP_PHONE_NUMBER_ID','WHATSAPP_GRAPH_VERSION','WHATSAPP_TEMPLATE'])
        return {'email':bool(email_ok),'emailProvider':provider or 'Sin configurar','whatsapp':bool(wa_ok),'publicUrl':self.get('OFFICE_PUBLIC_URL')}
    def http_json(self,url,payload,headers=None,method='POST'):
        body=json.dumps(payload).encode();req=urllib.request.Request(url,data=body,headers={'Content-Type':'application/json',**(headers or {})},method=method)
        try:
            with urllib.request.urlopen(req,timeout=25) as r:return r.status,json.loads(r.read() or b'{}')
        except urllib.error.HTTPError as e:
            # No se guardan cuerpos del proveedor: podrían incluir credenciales o datos personales.
            raise DeliveryError('El proveedor devolvió HTTP '+str(e.code),'retry' if e.code==429 else 'permanent') from None
        except (TimeoutError,socket.timeout,urllib.error.URLError):raise DeliveryError('Resultado no confirmado por el proveedor; requiere revisión.','uncertain') from None
    def send_email(self,p,subject,body,sender):
        prefix='MAIL_'+sender.upper()+'_';provider=self.get(prefix+'PROVIDER')
        if provider=='graph':
            tenant=self.get(prefix+'TENANT_ID');cache=self.token_cache.get(prefix)
            if not cache or cache[1]<time.time()+60:
                form=urllib.parse.urlencode({'client_id':self.get(prefix+'CLIENT_ID'),'client_secret':self.get(prefix+'CLIENT_SECRET'),'scope':'https://graph.microsoft.com/.default','grant_type':'client_credentials'}).encode()
                req=urllib.request.Request('https://login.microsoftonline.com/'+urllib.parse.quote(tenant,safe='')+'/oauth2/v2.0/token',data=form,headers={'Content-Type':'application/x-www-form-urlencoded'})
                try:
                    with urllib.request.urlopen(req,timeout=25) as r:token=json.load(r)
                except Exception:raise DeliveryError('No se pudo autorizar la cuenta Microsoft. Revisa registro de aplicación y permisos.') from None
                cache=(token['access_token'],time.time()+int(token.get('expires_in',3600)));self.token_cache[prefix]=cache
            address=urllib.parse.quote(self.get(prefix+'FROM'),safe='')
            message={'subject':subject,'body':{'contentType':'Text','content':body},'toRecipients':[{'emailAddress':{'address':address}} for address in p.get('recipients',[p['email']])]}
            if p.get('cc'):message['ccRecipients']=[{'emailAddress':{'address':address}} for address in p['cc']]
            status,data=self.http_json('https://graph.microsoft.com/v1.0/users/'+address+'/sendMail',{'message':message,'saveToSentItems':True},{'Authorization':'Bearer '+cache[0]})
            return 'Aceptada por proveedor','Microsoft Graph 202' if status==202 else 'Microsoft Graph'
        if provider!='smtp':raise DeliveryError('Proveedor de correo no configurado.')
        msg=email.message.EmailMessage();msg['From']=self.get(prefix+'FROM');msg['To']=', '.join(p.get('recipients',[p['email']]));msg['Subject']=subject;msg.set_content(body)
        if p.get('cc'):msg['Cc']=', '.join(p['cc'])
        port=int(self.get(prefix+'PORT','587'));host=self.get(prefix+'HOST');context=ssl.create_default_context()
        try:
            cls=smtplib.SMTP_SSL if port==465 else smtplib.SMTP
            with cls(host,port,timeout=25,**({'context':context} if port==465 else {})) as mail:
                if port!=465:mail.ehlo();mail.starttls(context=context);mail.ehlo()
                mail.login(self.get(prefix+'USER'),self.get(prefix+'PASSWORD'));mail.send_message(msg)
            return 'Aceptada por proveedor','SMTP aceptado'
        except smtplib.SMTPAuthenticationError:raise DeliveryError('El proveedor rechazó la autenticación del correo.') from None
        except (TimeoutError,socket.timeout,smtplib.SMTPServerDisconnected):raise DeliveryError('SMTP no confirmó el resultado. Revisar antes de reenviar.','uncertain') from None
        except smtplib.SMTPException:raise DeliveryError('SMTP rechazó el mensaje.') from None
    def send_whatsapp(self,p,subject,body):
        number=re.sub(r'\D','',p['whatsapp']);version=self.get('WHATSAPP_GRAPH_VERSION')
        if not re.fullmatch(r'v\d+\.\d+',version):raise DeliveryError('Versión de API WhatsApp no configurada correctamente.')
        # Plantilla de utilidad de tres parámetros, aprobada previamente en la cuenta del usuario.
        summary=' '.join(body.split())[:550]
        payload={'messaging_product':'whatsapp','to':number,'type':'template','template':{'name':self.get('WHATSAPP_TEMPLATE'),'language':{'code':self.get('WHATSAPP_LANGUAGE','es')},'components':[{'type':'body','parameters':[{'type':'text','text':p['name'][:60]},{'type':'text','text':(subject+' · '+summary)[:650]},{'type':'text','text':self.get('OFFICE_PUBLIC_URL')[:160]}]}]}}
        status,response=self.http_json('https://graph.facebook.com/'+version+'/'+self.get('WHATSAPP_PHONE_NUMBER_ID')+'/messages',payload,{'Authorization':'Bearer '+self.get('WHATSAPP_TOKEN')})
        return 'Aceptada por proveedor',(response.get('messages') or [{}])[0].get('id','Aceptada')

class ClosingConnection(sqlite3.Connection):
    def __exit__(self,*args):
        try:return super().__exit__(*args)
        finally:self.close()

class Store:
    def __init__(self,path,providers=None):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True);self.providers=providers or Providers();self.lock=threading.RLock();self.last_tick=None
        with self.connect() as c:
            c.executescript('''CREATE TABLE IF NOT EXISTS snapshot(id INTEGER PRIMARY KEY CHECK(id=1),revision INTEGER NOT NULL,body TEXT NOT NULL,updated TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS snapshot_history(revision INTEGER PRIMARY KEY,body TEXT NOT NULL,at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS outbox(id INTEGER PRIMARY KEY AUTOINCREMENT,dedupe TEXT UNIQUE NOT NULL,event TEXT NOT NULL,person_id TEXT NOT NULL,channel TEXT NOT NULL,payload TEXT NOT NULL,status TEXT NOT NULL,created TEXT NOT NULL,updated TEXT NOT NULL,attempts INTEGER NOT NULL DEFAULT 0,error TEXT,provider_id TEXT,next_attempt REAL NOT NULL DEFAULT 0,lease_until REAL NOT NULL DEFAULT 0);
            CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY,salt TEXT NOT NULL,password_hash TEXT NOT NULL,role TEXT NOT NULL,board TEXT,person_id TEXT NOT NULL,active INTEGER NOT NULL DEFAULT 1);
            CREATE TABLE IF NOT EXISTS sessions(token_hash TEXT PRIMARY KEY,username TEXT NOT NULL,expires REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY AUTOINCREMENT,at TEXT NOT NULL,actor TEXT NOT NULL,action TEXT NOT NULL,detail TEXT NOT NULL);''')
        try:os.chmod(self.path,0o600)
        except OSError:pass
    def connect(self):
        c=sqlite3.connect(self.path,timeout=15,factory=ClosingConnection);c.row_factory=sqlite3.Row;c.execute('PRAGMA busy_timeout=15000');return c
    def get(self,c=None):
        if c is not None:r=c.execute('SELECT * FROM snapshot WHERE id=1').fetchone()
        else:
            with self.connect() as conn:r=conn.execute('SELECT * FROM snapshot WHERE id=1').fetchone()
        return (json.loads(r['body']),r['revision']) if r else (None,0)
    def enqueue(self,c,event,person_id,channel,payload,key):
        now=stamp();c.execute('INSERT OR IGNORE INTO outbox(dedupe,event,person_id,channel,payload,status,created,updated) VALUES(?,?,?,?,?,?,?,?)',(key,event,person_id,channel,json.dumps(payload,ensure_ascii=False),'Programada',now,now))
    def save(self,s,expected,actor='SUP',migration=False):
        settings(s)
        ids=[t.get('id') for t in s.get('tasks',[])];people_ids=[p.get('id') for p in s.get('people',[])]
        if len(set(ids))!=len(ids) or len(set(people_ids))!=len(people_ids):raise ValueError('Códigos duplicados.')
        for t in s['tasks']:
            if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_-]{0,63}',t.get('id','')) or t.get('board') not in BOARDS:raise ValueError('Código o dependencia inválidos.')
            for key in ['due','original','assignedOn','executionStartedOn']:
                if t.get(key):civil(t[key])
            if any(p not in people_ids for p in t.get('assigneeIds',[])+t.get('participantIds',[])):raise ValueError('Persona asignada inexistente.')
            if t.get('board')=='JC' and any(p!='SUP' for p in t.get('assigneeIds',[])+t.get('participantIds',[])):raise ValueError('Las tareas de Jefatura solo se notifican a su titular.')
        with self.lock,self.connect() as c:
            c.execute('BEGIN IMMEDIATE');old,revision=self.get(c)
            if revision!=expected:raise RuntimeError('revision_conflict')
            previous={t['id']:t for t in (old or {}).get('tasks',[])}
            for t in s['tasks']:
                before=previous.get(t['id'])
                if before:t['assignmentVersion']=before.get('assignmentVersion',1)
                if before and before.get('original') and t.get('original')!=before.get('original'):raise ValueError('La fecha original es inmutable.')
                if not migration:
                    changed_assignment=before and (before.get('assigneeIds',[])!=t.get('assigneeIds',[]) or before.get('audience')!=t.get('audience'))
                    if not before or changed_assignment:
                        t['assignmentVersion']=(before or {}).get('assignmentVersion',0)+1
                        if not before and not t.get('assignedOn'):t['assignedOn']=dt.date.today().isoformat()
                        self.task_event(c,s,t,'assigned',f"{t['id']}:{t['assignmentVersion']}")
                    elif before.get('due')!=t.get('due'):self.task_event(c,s,t,'deadline',f"{t['id']}:{t.get('dateVersion',1)}:{t.get('due')}")
                    old_comments={m.get('id') for m in (before or {}).get('comments',[])}
                    for m in t.get('comments',[]):
                        if m.get('id') not in old_comments:self.task_event(c,s,t,'feedback',t['id']+':'+m['id'],{'commentId':m['id']})
            body=json.dumps(s,ensure_ascii=False);now=stamp();new_revision=revision+1
            c.execute('INSERT OR REPLACE INTO snapshot VALUES(1,?,?,?)',(new_revision,body,now));c.execute('INSERT INTO snapshot_history VALUES(?,?,?)',(new_revision,body,now));c.execute('DELETE FROM snapshot_history WHERE revision < ?',(new_revision-20,))
            c.execute('INSERT INTO audit(at,actor,action,detail) VALUES(?,?,?,?)',(now,actor,'Guardar estado','Revisión '+str(new_revision)))
            return new_revision
    def task_event(self,c,s,t,event,key,extra=None):
        if not active(t):return
        receivers=actors(s,t)
        if t.get('board')=='GEN' and 'email' in settings(s)['channels']:
            self.enqueue(c,event,'AREA_HEADS','email',{'taskId':t['id'],'assignmentVersion':t.get('assignmentVersion',1),**(extra or {})},event+':'+key+':AREA_HEADS:email')
        if not receivers:
            for channel in settings(s)['channels']:self.enqueue(c,event,'UNASSIGNED',channel,{'taskId':t['id'],**(extra or {})},event+':'+key+':UNASSIGNED:'+channel)
        for p in receivers:
            for channel in settings(s)['channels']:
                if t.get('board')=='GEN' and channel=='email':continue
                self.enqueue(c,event,p['id'],channel,{'taskId':t['id'],'assignmentVersion':t.get('assignmentVersion',1),**(extra or {})},event+':'+key+':'+p['id']+':'+channel)
    def schedule(self,now=None):
        with self.lock,self.connect() as c:
            c.execute('BEGIN IMMEDIATE');s,revision=self.get(c)
            if not s:return
            cfg=settings(s);local=(now or utcnow()).astimezone(ZoneInfo(cfg['timezone']));today=local.date();clock=local.strftime('%H:%M')
            if clock<cfg['dailyHour']:self.last_tick=stamp();return
            week_start=today-dt.timedelta(days=(today.isoweekday()-cfg['weeklyDay'])%7)
            for p in ready_people(s):
                tasks=scope_for(s,p);daily=[t for t in tasks if t.get('due') and civil(t['due'])<=today+dt.timedelta(days=cfg['daysBefore'])]
                for channel in cfg['channels']:
                    channel_tasks=[t for t in tasks if channel!='email' or t.get('board')!='GEN']
                    daily=[t for t in channel_tasks if t.get('due') and civil(t['due'])<=today+dt.timedelta(days=cfg['daysBefore'])]
                    if daily:self.enqueue(c,'daily',p['id'],channel,{'day':today.isoformat()},f"daily:{today}:{p['id']}:{channel}")
                    if today.isoweekday()==cfg['weeklyDay'] and (channel_tasks or cfg['weeklyIncludeEmpty']):self.enqueue(c,'weekly',p['id'],channel,{'week':week_start.isoformat()},f"weekly:{week_start}:{p['id']}:{channel}")
            general=[t for t in s['tasks'] if active(t) and t.get('board')=='GEN']
            if general and 'email' in cfg['channels']:
                if today.isoweekday()==cfg['weeklyDay']:self.enqueue(c,'weekly','AREA_HEADS','email',{'week':week_start.isoformat()},f'weekly:{week_start}:AREA_HEADS:email')
                if any(t.get('due') and civil(t['due'])<=today+dt.timedelta(days=cfg['daysBefore']) for t in general):self.enqueue(c,'daily','AREA_HEADS','email',{'day':today.isoformat()},f'daily:{today}:AREA_HEADS:email')
            self.last_tick=stamp()
    def render(self,s,job,now=None):
        cfg=settings(s);today=(now or utcnow()).astimezone(ZoneInfo(cfg['timezone'])).date();payload=json.loads(job['payload']) if isinstance(job['payload'],str) else job['payload']
        group=job['person_id']=='AREA_HEADS'
        p=next((p for p in ready_people(s) if p['id']==job['person_id']),None)
        if group:
            heads=[p for p in ready_people(s) if p.get('role')=='head' and p.get('board') in ['IC','ID','GT','SP']]
            if {p['board'] for p in heads}!={'IC','ID','GT','SP'} or any(not p.get('email') for p in heads):return None,None,None,'Falta configurar el correo de alguno de los cuatro jefes.'
            sup=next((p for p in ready_people(s) if p['id']=='SUP'),None)
            p={'id':'AREA_HEADS','name':'Jefes de área y Planeación','email':heads[0]['email'],'recipients':[p['email'] for p in heads],'cc':[sup['email']] if cfg['includeSupervisor'] and sup and sup.get('email') else []}
        if not p:return None,None,None,'Destinatario sin asignar o inactivo'
        event=job['event'];tasks=[t for t in s['tasks'] if active(t) and t.get('board')=='GEN'] if group else scope_for(s,p)
        if not group and job['channel']=='email':tasks=[t for t in tasks if t.get('board')!='GEN']
        if event in ['assigned','deadline','feedback']:
            t=next((t for t in tasks if t['id']==payload['taskId']),None)
            if not t:return None,None,None,'Actividad cerrada o destinatario sin participación vigente'
            if event=='assigned' and t.get('assignmentVersion',1)!=payload.get('assignmentVersion',1):return None,None,None,'Asignación anterior sustituida'
            title={'assigned':'Nueva tarea asignada','deadline':'Actualización del plazo','feedback':'Retroalimentación de tarea'}[event]
            text=task_text(t,today)
            if event=='feedback':
                m=next((m for m in t.get('comments',[]) if m['id']==payload.get('commentId')),None)
                if m:text+='\nRetroalimentación: '+m['message']
        else:
            if event=='daily':
                if payload['day']!=today.isoformat():return None,None,None,'Resumen diario de fecha anterior'
                tasks=[t for t in tasks if t.get('due') and civil(t['due'])<=today+dt.timedelta(days=cfg['daysBefore'])]
                if not tasks:return None,None,None,'Sin tareas vigentes en la ventana de aviso'
                title='Control diario: vencidas, hoy y próximos '+str(cfg['daysBefore'])+' días'
            else:
                if today.isoweekday()!=cfg['weeklyDay'] and not job.get('preview'):return None,None,None,'El plan semanal se envía únicamente el día configurado'
                week=today-dt.timedelta(days=(today.isoweekday()-cfg['weeklyDay'])%7)
                if payload['week']!=week.isoformat():return None,None,None,'Resumen de semana anterior'
                title='Plan semanal de tareas · '+week.isoformat()
            text='\n\n'.join(task_text(t,today) for t in sorted_tasks(tasks)) or 'No tienes tareas abiertas asignadas para este corte.'
        public_url=self.providers.get('OFFICE_PUBLIC_URL')
        reply='Actualiza avances, confirma recibido y plantea dudas en: '+public_url if public_url.startswith('https://') else 'Responde este correo indicando el código de tarea para confirmar recibido, reportar avances o plantear un bloqueo.'
        if event in ['assigned','deadline','feedback']:title='[GABY '+payload['taskId']+'] '+title
        unknown=sum(1 for t in s['tasks'] if t.get('status')=='Por confirmar' and not t.get('excluded') and (group and t.get('board')=='GEN' or not group and (p['id']=='SUP' or p.get('role')=='head' and t.get('board')==p.get('board'))))
        body=f"Hola, {p['name']}.\n\n{title}\n\n{text}"+(f'\n\nAdemás hay {unknown} registros importados por confirmar; no se consideran completados ni pendientes validados.' if event=='weekly' and unknown else '')+'\n\n'+reply
        if job['channel']=='whatsapp' and cfg.get('whatsappMode')=='api' and event in ['daily','weekly']:
            late=sum(1 for t in tasks if t.get('due') and civil(t['due'])<today);body=f"{len(tasks)} tareas abiertas en este aviso; {late} vencidas. "+' · '.join(task_text(t,today).replace('\n',' ') for t in sorted_tasks(tasks)[:2])+'. Detalle completo en correo y tablero: '+self.providers.get('OFFICE_PUBLIC_URL')
        return p,title,body,None
    def dispatch(self,limit=30,now=None):
        for _ in range(limit):
            with self.lock,self.connect() as c:
                c.execute('BEGIN IMMEDIATE');s,rev=self.get(c)
                if not s:return
                row=c.execute("SELECT * FROM outbox WHERE status IN ('Programada','Pendiente de configuración') AND next_attempt<=? AND lease_until<=? ORDER BY id LIMIT 1",(time.time(),time.time())).fetchone()
                if not row:return
                job=dict(row);c.execute("UPDATE outbox SET status='Procesando',lease_until=?,updated=? WHERE id=?",(time.time()+120,stamp(),job['id']))
            # Una operación en vuelo que pierde respuesta se reconcilia manualmente; no se reenvía a ciegas.
            p,subject,body,reason=self.render(s,job,now)
            if reason:
                payload=json.loads(job['payload']);task=next((t for t in s['tasks'] if t['id']==payload.get('taskId')),None)
                waiting=(job['person_id']=='UNASSIGNED' and task and active(task) and not actors(s,task)) or (job['person_id']!='UNASSIGNED' and 'sin asignar' in reason) or 'Falta configurar' in reason
                self.finish_job(job['id'],'Pendiente de configuración' if waiting else 'Cancelada',reason,delay=120 if waiting else 0);continue
            cfg=settings(s);status=self.providers.status(cfg['sender']);channel=job['channel'];reason=None
            if not cfg['notificationsEnabled']:reason='Activa notificaciones después de configurar contactos y conexiones.'
            elif channel=='email' and cfg.get('emailMode')=='gaby':
                self.finish_job(job['id'],'Lista para GABY','GABY enviará desde la cuenta Gmail autorizada en su ejecución.');continue
            elif channel=='whatsapp' and cfg.get('whatsappMode')=='app':
                if re.fullmatch(r'\+?[1-9]\d{7,14}',p.get('whatsapp','')):self.finish_job(job['id'],'Lista para WhatsApp','Abrir en la app personal y confirmar el envío.')
                else:self.finish_job(job['id'],'Pendiente de configuración','Falta el número internacional de WhatsApp.',delay=120)
                continue
            elif not status[channel]:reason='Conexión de '+channel+' pendiente de configuración.'
            elif channel=='email' and not all(re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',address) for address in p.get('recipients',[p.get('email','')])+p.get('cc',[])):reason='Correo del destinatario pendiente o inválido.'
            elif channel=='whatsapp' and (not p.get('whatsappConsent') or not re.fullmatch(r'\+?[1-9]\d{7,14}',p.get('whatsapp',''))):reason='Falta número internacional o consentimiento de WhatsApp.'
            if reason:self.finish_job(job['id'],'Pendiente de configuración',reason,delay=120);continue
            # Releer antes de la llamada externa: evita enviar una tarea cerrada/reasignada mientras esperaba.
            fresh,_=self.get();p,subject,body,reason=self.render(fresh,job,now)
            if reason:self.finish_job(job['id'],'Cancelada',reason);continue
            try:
                outcome,provider_id=self.providers.send_email(p,subject,body,cfg['sender']) if channel=='email' else self.providers.send_whatsapp(p,subject,body)
                self.finish_job(job['id'],outcome,None,provider_id,attempt=True)
            except DeliveryError as e:
                retry=e.kind=='retry' and job['attempts']<4
                self.finish_job(job['id'],'Programada' if retry else 'Resultado incierto' if e.kind=='uncertain' else 'Fallida',str(e),delay=60*2**job['attempts'] if retry else 0,attempt=True)
            except Exception:self.finish_job(job['id'],'Resultado incierto','Error no confirmado; revisar antes de reenviar.',attempt=True)
    def finish_job(self,id,status,error=None,provider_id=None,delay=0,attempt=False):
        with self.connect() as c:c.execute('UPDATE outbox SET status=?,error=?,provider_id=COALESCE(?,provider_id),updated=?,lease_until=0,next_attempt=?,attempts=attempts+? WHERE id=?',(status,error,provider_id,stamp(),time.time()+delay,1 if attempt else 0,id))
    def recover(self):
        with self.connect() as c:c.execute("UPDATE outbox SET status='Resultado incierto',error='Se interrumpió un envío. Revisar el proveedor antes de repetir.',lease_until=0 WHERE status IN ('Procesando','Procesando por GABY') AND lease_until<?",(time.time(),))
    def jobs(self,limit=150):
        with self.connect() as c:return [dict(r) for r in c.execute('SELECT id,event,person_id,channel,status,created,updated,attempts,error,provider_id FROM outbox ORDER BY id DESC LIMIT ?',(limit,))]
    def preview(self,event,person_id):
        s,_=self.get();cfg=settings(s);today=utcnow().astimezone(ZoneInfo(cfg['timezone'])).date();week=today-dt.timedelta(days=(today.isoweekday()-cfg['weeklyDay'])%7)
        p,subject,body,reason=self.render(s,{'event':event,'person_id':person_id,'channel':'email','preview':True,'payload':{'day':today.isoformat(),'week':week.isoformat()}},None)
        return {'subject':subject,'body':body,'reason':reason,'recipient':p.get('email') if p else None}
    def compose_whatsapp(self,id):
        with self.connect() as c:r=c.execute("SELECT * FROM outbox WHERE id=? AND channel='whatsapp'",(id,)).fetchone()
        if not r:raise ValueError('Aviso de WhatsApp no encontrado.')
        s,_=self.get();p,subject,body,reason=self.render(s,dict(r))
        if reason:raise ValueError(reason)
        phone=re.sub(r'\D','',p.get('whatsapp',''))
        if not re.fullmatch(r'[1-9]\d{7,14}',phone):raise ValueError('Número de WhatsApp pendiente o inválido.')
        return {'url':'https://wa.me/'+phone+'?text='+urllib.parse.quote(subject+'\n\n'+body),'body':body,'recipient':p['name'],'phone':p['whatsapp']}
    def agent_claim(self,task_id=None,limit=15):
        self.schedule();self.dispatch();claimed=[]
        current,_=self.get()
        if not current or not settings(current)['notificationsEnabled']:return []
        with self.lock,self.connect() as c:
            c.execute('BEGIN IMMEDIATE')
            rows=c.execute("SELECT * FROM outbox WHERE status IN ('Lista para GABY','Lista para WhatsApp') ORDER BY id LIMIT 100").fetchall()
            for r in rows:
                job=dict(r);payload=json.loads(job['payload'])
                if task_id and payload.get('taskId')!=task_id:continue
                c.execute("UPDATE outbox SET status='Procesando por GABY',lease_until=?,updated=? WHERE id=?",(time.time()+900,stamp(),job['id']));claimed.append(job)
                if len(claimed)>=limit:break
        result=[];s,_=self.get()
        for job in claimed:
            cfg=settings(s)
            if job['channel'] not in cfg['channels'] or job['channel']=='email' and cfg.get('emailMode')!='gaby' or job['channel']=='whatsapp' and cfg.get('whatsappMode')!='app':self.finish_job(job['id'],'Cancelada','El usuario cambió canal o método de envío.');continue
            p,subject,body,reason=self.render(s,job)
            if reason:self.finish_job(job['id'],'Cancelada',reason);continue
            result.append({'id':job['id'],'channel':job['channel'],'event':job['event'],'personId':job['person_id'],'from':s.get('officeSettings',{}).get('senderEmail'),'to':p.get('recipients',[p.get('email')]),'cc':p.get('cc',[]),'whatsapp':p.get('whatsapp'),'subject':subject,'body':body,'recipientName':p['name']})
        return result
    def agent_check(self,id):
        with self.connect() as c:r=c.execute("SELECT * FROM outbox WHERE id=? AND status='Procesando por GABY'",(id,)).fetchone()
        if not r:raise ValueError('Reserva no vigente o aviso ya procesado.')
        s,_=self.get()
        if not settings(s)['notificationsEnabled']:raise ValueError('Los avisos fueron desactivados.')
        p,subject,body,reason=self.render(s,dict(r))
        if reason:self.finish_job(id,'Cancelada',reason);return {'cancelled':True,'reason':reason}
        return {'id':id,'channel':r['channel'],'from':s.get('officeSettings',{}).get('senderEmail'),'to':p.get('recipients',[p.get('email')]),'cc':p.get('cc',[]),'whatsapp':p.get('whatsapp'),'subject':subject,'body':body,'recipientName':p['name']}
    def worker(self,stop):
        while not stop.is_set():
            try:self.recover();self.schedule();self.dispatch()
            except Exception:pass # Errores se inspeccionan en el centro de notificaciones; nunca se imprimen secretos.
            stop.wait(30)
