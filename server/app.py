"""Servidor local persistente. Modo compartido con sesiones y ámbito por usuario."""
from __future__ import annotations
import argparse,copy,getpass,hashlib,hmac,http.cookies,json,os,secrets,sqlite3,threading,time,urllib.parse,smtplib,ssl
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from engine import Store,Providers,settings,BOARDS
from portal import can_read,portal_snapshot,mutate,provision_accounts

def password_hash(password,salt):return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),600000).hex()
def create_user(store,username,password,role,board,person_id):
    if len(password)<12:raise ValueError('Usa al menos 12 caracteres para la contraseña.')
    if role not in ['supervisor','head','member'] or (role!='supervisor' and board not in ['IC','ID','GT','SP']):raise ValueError('Rol o área inválidos.')
    salt=secrets.token_hex(16)
    with store.connect() as c:c.execute('INSERT OR REPLACE INTO users VALUES(?,?,?,?,?,?,1)',(username.casefold(),salt,password_hash(password,salt),role,board,person_id))
def scoped(s,user):
    if s is None or user['role']=='supervisor':return s
    result=copy.deepcopy(s);result['tasks']=[t for t in result['tasks'] if can_read(user,t)]
    ids={t['id'] for t in result['tasks']};result['mits']=[m for m in result.get('mits',[]) if m.get('task') in ids and m.get('accountId',user['person_id'])==user['person_id']]
    result['people']=[p for p in result.get('people',[]) if p.get('board')==user.get('board') or p['id'] in [user['person_id'],'SUP']]
    result['exclusions']=[e for e in result.get('exclusions',[]) if e.get('id') in ids];result['notifications']=[]
    return result
def merge_update(current,proposed,user):
    if user['role']=='supervisor':return proposed
    merged=copy.deepcopy(current);by_id={t['id']:t for t in merged['tasks']};updates={t['id']:t for t in proposed.get('tasks',[])}
    allowed={'reported','updates','updated','status','statusEvents','statusChangedOn','executionStartedOn','block','nextAction','history','comments','acknowledgedAt','acknowledgedBy','capacityWarning','sourceVerified','sourceReview','dateRequests','closure','checks'}
    for id,t in updates.items():
        before=by_id.get(id)
        if not before:
            if user['role']!='head' or t.get('board')!=user['board']:raise PermissionError('No puedes crear tareas en esa dependencia.')
            if t.get('status') in ['Completada','Cancelada'] or t.get('closure',{}).get('status')=='Aprobada':raise PermissionError('El cierre requiere aprobación del Jefe del Centro.')
            if any(c.get('status')=='approved' for c in t.get('checks',[])):raise PermissionError('Los controles nuevos requieren revisión del supervisor.')
            merged['tasks'].append(t);continue
        if not can_read(user,before):raise PermissionError('Actividad fuera de tu ámbito.')
        if user['role']=='head' and before.get('board')==user['board']:allowed_here=allowed|{'title','responsible','assigneeIds','participantIds','priority','assignedOn','deliverable','observations','email','start','important','importanceReason','audience'}
        else:allowed_here=allowed
        if t.get('status') in ['Completada','Cancelada'] and t.get('status')!=before.get('status'):raise PermissionError('El cierre requiere aprobación del Jefe del Centro.')
        if t.get('due')!=before.get('due') or t.get('original')!=before.get('original'):raise PermissionError('Solicita aprobación para cambiar la fecha.')
        old_resolved=[r for r in before.get('dateRequests',[]) if r.get('status')!='Pendiente'];new_resolved=[r for r in t.get('dateRequests',[]) if r.get('status')!='Pendiente']
        if old_resolved!=new_resolved:raise PermissionError('No puedes resolver solicitudes de fecha.')
        old_checks={c['id']:c for c in before.get('checks',[])}
        for check in t.get('checks',[]):
            old=old_checks.get(check['id'])
            if check.get('status')=='approved' and (not old or old.get('status')!='approved'):raise PermissionError('La evidencia necesita revisión autorizada.')
        for field in set(t)|set(before):
            if field not in allowed_here and t.get(field)!=before.get(field):raise PermissionError('Campo no editable: '+field)
        for key in ['updates','history']:
            old=before.get(key,[]);new=t.get(key,[])
            if old and new[-len(old):]!=old:raise PermissionError('El historial se conserva; agrega una actualización.')
        old_messages={m['id']:m for m in before.get('comments',[])}
        for msg in t.get('comments',[]):
            old=old_messages.get(msg['id'])
            if old and (msg.get('message')!=old.get('message') or msg.get('authorId')!=old.get('authorId')):raise PermissionError('No puedes reescribir mensajes anteriores.')
            if not old:msg['authorId']=user['person_id'];msg['authorName']=user['username']
        by_id[id].update(t)
    own_people={p['id'] for p in current.get('people',[]) if p['id']==user['person_id'] or (user['role']=='head' and p.get('board')==user['board'])}
    incoming_people={p['id']:p for p in proposed.get('people',[]) if p['id'] in own_people}
    contact_fields={'name','email','whatsapp','whatsappConsent','consentRecordedAt'}
    for person in merged.get('people',[]):
        incoming=incoming_people.get(person['id'])
        if incoming:
            if any(incoming.get(k)!=person.get(k) for k in ['id','board','role','active']):raise PermissionError('El supervisor administra roles y dependencias.')
            person.update({k:incoming[k] for k in contact_fields if k in incoming})
    merged['mits']=[m for m in merged.get('mits',[]) if m.get('accountId')!=user['person_id']]+[{**m,'accountId':user['person_id']} for m in proposed.get('mits',[])]
    return merged

class OfficeServer(ThreadingHTTPServer):
    daemon_threads=True
    def __init__(self,address,store,app_path,shared=False):
        super().__init__(address,Handler);self.store=store;self.app_path=Path(app_path);self.shared=shared;self.failures={};self.stop=threading.Event()
        self.source_root=Path(__file__).resolve().parent.parent
        token_file=store.path.parent/'agent-token'
        if not token_file.exists():
            fd=os.open(token_file,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            with os.fdopen(fd,'w') as f:f.write(secrets.token_urlsafe(48))
        self.agent_token=token_file.read_text().strip()
        self.worker_thread=threading.Thread(target=store.worker,args=(self.stop,),daemon=True);self.worker_thread.start()
class Handler(BaseHTTPRequestHandler):
    server_version='OfficeTasks/4'
    def log_message(self,*args):pass
    def reply(self,code,body,headers=None,raw=False):
        data=body if raw else json.dumps(body,ensure_ascii=False).encode()
        self.send_response(code);self.send_header('Content-Type','text/html; charset=utf-8' if raw else 'application/json; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','same-origin');self.send_header('X-Frame-Options','DENY')
        for k,v in (headers or {}).items():self.send_header(k,v)
        self.end_headers();self.wfile.write(data)
    def host_ok(self):
        host=self.headers.get('Host','').split(':')[0].casefold();public=urllib.parse.urlparse(os.environ.get('OFFICE_PUBLIC_URL','')).hostname
        return host in {'127.0.0.1','localhost','::1',public} and bool(host)
    def user(self,allow_agent=True):
        bearer=self.headers.get('Authorization','')
        if allow_agent and self.client_address[0] in ['127.0.0.1','::1'] and bearer and hmac.compare_digest(bearer,'Bearer '+self.server.agent_token):return {'username':'GABY','role':'supervisor','board':'JC','person_id':'SUP','mode':'agent'}
        cookie=http.cookies.SimpleCookie(self.headers.get('Cookie',''));token=cookie.get('office_session')
        if not token:return None
        digest=hashlib.sha256(token.value.encode()).hexdigest()
        with self.server.store.connect() as c:r=c.execute('SELECT u.* FROM users u JOIN sessions s ON s.username=u.username WHERE s.token_hash=? AND s.expires>? AND u.active=1',(digest,time.time())).fetchone()
        return {k:r[k] for k in ['username','role','board','person_id']}|{'mode':'shared'} if r else None
    def guard(self):
        if not self.host_ok():self.reply(403,{'error':'Host no autorizado.'});return None
        user=self.user()
        if not user:self.reply(401,{'error':'Inicia sesión.','shared':self.server.shared});return None
        return user
    def payload(self):
        if self.headers.get('X-Office-Request')!='1' or self.headers.get('Content-Type','').split(';')[0]!='application/json':raise PermissionError('Solicitud de aplicación requerida.')
        origin=self.headers.get('Origin')
        allowed={'http://'+self.headers.get('Host',''),'https://'+self.headers.get('Host',''),os.environ.get('OFFICE_PUBLIC_URL','').rstrip('/')}
        if origin and origin not in allowed:raise PermissionError('Origen no autorizado.')
        size=int(self.headers.get('Content-Length','0'))
        if not 0<size<=8*1024*1024:raise ValueError('Tamaño de solicitud no válido.')
        return json.loads(self.rfile.read(size))
    def do_GET(self):
        path=urllib.parse.urlparse(self.path).path
        if not self.host_ok():self.reply(403,{'error':'Host no autorizado.'});return
        if path in ['/','/index.html','/equipo/','/equipo','/centro/']:
            user=self.user(False)
            target=self.server.app_path if path=='/centro/' and user and user['role']=='supervisor' else self.server.source_root/'src/portal.html'
            self.reply(200,target.read_bytes(),raw=True);return
        if path=='/api/portal/state':
            user=self.user(False)
            if not user:self.reply(401,{'error':'Inicia sesión con tu correo registrado.','shared':True});return
            self.reply(200,portal_snapshot(self.server.store,user));return
        user=self.guard()
        if not user:return
        if path=='/api/state':
            if user['role']!='supervisor':self.reply(403,{'error':'Consulta tus tareas desde el módulo personal.'});return
            s,rev=self.server.store.get();self.reply(200,{'state':scoped(s,user),'revision':rev,'me':user});return
        if path=='/api/notifications':
            s,rev=self.server.store.get();jobs=self.server.store.jobs()
            if user['role']!='supervisor':jobs=[j for j in jobs if j['person_id']==user['person_id']]
            self.reply(200,{'jobs':jobs,'providers':self.server.store.providers.status(settings(s)['sender'] if s else 'office'),'lastSchedulerRun':self.server.store.last_tick,'schedulerRunning':self.server.worker_thread.is_alive(),'shared':self.server.shared});return
        if path=='/api/accounts':
            if user['role']!='supervisor':self.reply(403,{'error':'Solo el supervisor administra accesos.'});return
            with self.server.store.connect() as c:accounts=[{k:r[k] for k in ['username','role','board','person_id','active']} for r in c.execute('SELECT username,role,board,person_id,active FROM users')]
            self.reply(200,{'accounts':accounts});return
        self.reply(404,{'error':'Ruta no disponible.'})
    def do_POST(self):
        try:
            if not self.host_ok():raise PermissionError('Host no autorizado.')
            path=urllib.parse.urlparse(self.path).path;data=self.payload()
            if path in ['/api/login','/api/portal/login']:
                key=self.client_address[0]+':'+str(data.get('username','')).casefold();attempts=[t for t in self.server.failures.get(key,[]) if t>time.time()-900]
                if len(attempts)>=5:self.reply(429,{'error':'Demasiados intentos. Intenta de nuevo más tarde.'});return
                with self.server.store.connect() as c:r=c.execute('SELECT * FROM users WHERE username=? AND active=1',(str(data.get('username','')).casefold(),)).fetchone()
                if not r or not hmac.compare_digest(password_hash(str(data.get('password','')),r['salt']),r['password_hash']):self.server.failures[key]=attempts+[time.time()];self.reply(401,{'error':'Usuario o contraseña incorrectos.'});return
                token=secrets.token_urlsafe(40);digest=hashlib.sha256(token.encode()).hexdigest()
                self.server.failures.pop(key,None)
                with self.server.store.connect() as c:c.execute('INSERT INTO sessions VALUES(?,?,?)',(digest,r['username'],time.time()+8*3600))
                secure='; Secure' if os.environ.get('OFFICE_PUBLIC_URL','').startswith('https://') else ''
                self.reply(200,{'ok':True},{'Set-Cookie':'office_session='+token+'; HttpOnly; SameSite=Strict; Path=/; Max-Age=28800'+secure});return
            if path=='/api/portal/logout':
                cookie=http.cookies.SimpleCookie(self.headers.get('Cookie',''));token=cookie.get('office_session')
                if token:
                    with self.server.store.connect() as c:c.execute('DELETE FROM sessions WHERE token_hash=?',(hashlib.sha256(token.value.encode()).hexdigest(),))
                self.reply(200,{'ok':True},{'Set-Cookie':'office_session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0'});return
            if path in ['/api/portal/update','/api/portal/password']:
                user=self.user(False)
                if not user:self.reply(401,{'error':'La sesión expiró. Vuelve a ingresar.'});return
                if path.endswith('/update'):self.reply(200,mutate(self.server.store,user,data));return
                old=str(data.get('current',''));new=str(data.get('password',''))
                if len(new)<12:raise ValueError('La nueva contraseña debe tener al menos 12 caracteres.')
                with self.server.store.connect() as c:
                    r=c.execute('SELECT * FROM users WHERE username=?',(user['username'],)).fetchone()
                    if not hmac.compare_digest(password_hash(old,r['salt']),r['password_hash']):raise ValueError('Contraseña actual incorrecta.')
                    salt=secrets.token_hex(16);c.execute('UPDATE users SET salt=?,password_hash=? WHERE username=?',(salt,password_hash(new,salt),user['username']));c.execute('DELETE FROM sessions WHERE username=?',(user['username'],))
                self.reply(200,{'ok':True},{'Set-Cookie':'office_session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0'});return
            user=self.guard()
            if not user:return
            if path=='/api/accounts/provision':
                if user['role']!='supervisor':raise PermissionError('Solo el supervisor habilita cuentas.')
                self.reply(200,provision_accounts(self.server.store));return
            if path=='/api/state':
                if user['role']!='supervisor':raise PermissionError('Registra tus avances desde tu módulo personal.')
                current,rev=self.server.store.get()
                if data.get('revision')!=rev:self.reply(409,{'error':'Otro usuario guardó cambios. Conserva tu copia y recarga la versión central.','revision':rev});return
                if current is None and user['role']!='supervisor':raise PermissionError('El supervisor debe inicializar el tablero.')
                proposed=data.get('state')
                if not isinstance(proposed,dict) or not isinstance(proposed.get('tasks'),list):raise ValueError('Estado inválido.')
                merged=merge_update(current,proposed,user) if current else proposed
                before={t['id']:t for t in (current or {}).get('tasks',[])}
                for t in merged['tasks']:
                    old_ids={m['id'] for m in before.get(t['id'],{}).get('comments',[])}
                    for msg in t.get('comments',[]):
                        if msg['id'] not in old_ids:msg['authorId']=user['person_id'];msg['authorName']=user['username']
                revision=self.server.store.save(merged,rev,user['username'],migration=current is None)
                if user['role']=='supervisor':provision_accounts(self.server.store)
                self.reply(200,{'revision':revision});return
            if path=='/api/preview':
                if user['role']!='supervisor' and data.get('personId')!=user['person_id']:raise PermissionError('Solo puedes previsualizar tus avisos.')
                if data.get('event') not in ['daily','weekly']:raise ValueError('Tipo de aviso inválido.')
                self.reply(200,self.server.store.preview(data['event'],data['personId']));return
            if path=='/api/notifications/refresh':
                if user['role']!='supervisor':raise PermissionError('Solo el supervisor puede revisar la agenda.')
                self.server.store.schedule();self.reply(200,{'ok':True});return
            if path=='/api/agent/jobs/claim':
                if user['role']!='supervisor':raise PermissionError('Solo el agente del supervisor puede procesar la cola completa.')
                self.reply(200,{'jobs':self.server.store.agent_claim(data.get('taskId'),min(20,int(data.get('limit',15))))});return
            if path=='/api/agent/jobs/check':
                if user['role']!='supervisor':raise PermissionError('Operación del agente supervisor.')
                self.reply(200,self.server.store.agent_check(int(data['id'])));return
            if path=='/api/agent/jobs/result':
                if user['role']!='supervisor':raise PermissionError('Operación del agente supervisor.')
                state_map={'accepted':'Aceptada por proveedor','app_sent':'Enviada en app por GABY','failed':'Fallida','uncertain':'Resultado incierto'}
                if data.get('status') not in state_map:raise ValueError('Estado de resultado no válido.')
                id=int(data['id'])
                with self.server.store.connect() as c:r=c.execute('SELECT status FROM outbox WHERE id=?',(id,)).fetchone()
                if not r or r['status']!='Procesando por GABY':raise ValueError('El aviso no está reservado por GABY o ya se resolvió.')
                self.server.store.finish_job(id,state_map[data['status']],str(data.get('note',''))[:300],str(data.get('providerId',''))[:200] or None,attempt=True);self.reply(200,{'ok':True});return
            if path in ['/api/notifications/whatsapp','/api/notifications/whatsapp-sent']:
                id=int(data['id']);job=next((j for j in self.server.store.jobs(500) if j['id']==id),None)
                if not job or (user['role']!='supervisor' and job['person_id']!=user['person_id']):raise PermissionError('Aviso fuera de tu ámbito.')
                if path.endswith('-sent'):
                    if data.get('confirmed') is not True:raise ValueError('Confirma que ya enviaste el mensaje en la app.')
                    self.server.store.finish_job(id,'Enviada manualmente','El usuario confirmó el envío en la app; sin confirmación de entrega.');self.reply(200,{'ok':True});return
                self.reply(200,self.server.store.compose_whatsapp(id));return
            if path=='/api/connections/gmail':
                if user['role']!='supervisor':raise PermissionError('Solo el supervisor conecta el remitente.')
                address=str(data.get('email','')).strip();password=str(data.get('appPassword','')).replace(' ','')
                if not address.casefold().endswith('@gmail.com') or '\n' in address or '\r' in address:raise ValueError('Escribe tu dirección personal de Gmail.')
                if not password:raise ValueError('Ingresa la contraseña de aplicación de Google en este formulario local.')
                try:
                    with smtplib.SMTP('smtp.gmail.com',587,timeout=20) as smtp:smtp.ehlo();smtp.starttls(context=ssl.create_default_context());smtp.ehlo();smtp.login(address,password)
                except Exception:raise ValueError('Gmail no autorizó la conexión. Revisa dirección y contraseña de aplicación; no se envió correo.') from None
                values={'MAIL_PERSONAL_PROVIDER':'smtp','MAIL_PERSONAL_HOST':'smtp.gmail.com','MAIL_PERSONAL_PORT':'587','MAIL_PERSONAL_USER':address,'MAIL_PERSONAL_FROM':address,'MAIL_PERSONAL_PASSWORD':password}
                secret_file=self.server.store.path.parent/'provider-secrets.json';fd=os.open(secret_file,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
                with os.fdopen(fd,'w') as f:json.dump(values,f)
                os.chmod(secret_file,0o600);os.environ.update(values);self.reply(200,{'ok':True,'email':address});return
            if path=='/api/logout':
                cookie=http.cookies.SimpleCookie(self.headers.get('Cookie',''));token=cookie.get('office_session')
                if token:
                    with self.server.store.connect() as c:c.execute('DELETE FROM sessions WHERE token_hash=?',(hashlib.sha256(token.value.encode()).hexdigest(),))
                self.reply(200,{'ok':True},{'Set-Cookie':'office_session=; Max-Age=0; HttpOnly; SameSite=Strict; Path=/'});return
            self.reply(404,{'error':'Ruta no disponible.'})
        except PermissionError as e:self.reply(403,{'error':str(e)})
        except (ValueError,KeyError,TypeError,json.JSONDecodeError) as e:self.reply(422,{'error':str(e)[:220]})
        except RuntimeError as e:self.reply(409 if str(e)=='revision_conflict' else 500,{'error':'Conflicto de revisión. Conserva tu copia local y recarga.'})
        except Exception:self.reply(500,{'error':'No se pudo completar la operación. Conserva tu copia e inténtalo de nuevo.'})

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--app',required=True);parser.add_argument('--data-dir',default='runtime-private');parser.add_argument('--host',default='127.0.0.1');parser.add_argument('--port',type=int,default=8768);parser.add_argument('--shared',action='store_true');parser.add_argument('--env-file');parser.add_argument('--add-user');parser.add_argument('--role',default='supervisor');parser.add_argument('--board',default='JC');parser.add_argument('--person-id',default='SUP');args=parser.parse_args()
    if args.env_file:
        for line in Path(args.env_file).read_text().splitlines():
            line=line.strip()
            if line and not line.startswith('#') and '=' in line:
                k,v=line.split('=',1)
                if re_env_key(k):os.environ[k]=v.strip().strip('"').strip("'")
    store=Store(Path(args.data_dir)/'office.sqlite3')
    secret_file=Path(args.data_dir)/'provider-secrets.json'
    if secret_file.exists():os.environ.update({k:str(v) for k,v in json.loads(secret_file.read_text()).items() if re_env_key(k)})
    if args.add_user:
        first=getpass.getpass('Contraseña nueva (mínimo 12 caracteres): ');second=getpass.getpass('Repite la contraseña: ')
        if first!=second:raise SystemExit('Las contraseñas no coinciden.')
        create_user(store,args.add_user,first,args.role,args.board,args.person_id);print('Usuario guardado.');return
    if args.host not in ['127.0.0.1','localhost','::1'] and (not args.shared or not os.environ.get('OFFICE_PUBLIC_URL','').startswith('https://')):raise SystemExit('El acceso de red requiere --shared y URL HTTPS con proxy TLS.')
    if args.shared:
        if 'const INITIAL_DATA = null;' not in Path(args.app).read_text():raise SystemExit('En modo compartido usa el HTML público sin datos reales incrustados.')
        with store.connect() as c:
            if not c.execute("SELECT 1 FROM users WHERE role='supervisor' AND active=1").fetchone():raise SystemExit('Crea primero una cuenta supervisora con --add-user.')
    if 'const INITIAL_DATA = null;' not in Path(args.app).read_text():args.app=str(Path(__file__).resolve().parent.parent/'index.html')
    provision_accounts(store)
    server=OfficeServer((args.host,args.port),store,args.app,args.shared)
    print('Tablero disponible en http://'+args.host+':'+str(args.port)+' · '+'acceso por cuentas; API de GABY con token privado',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.stop.set();server.server_close()
def re_env_key(key):return key and all(c.isupper() or c.isdigit() or c=='_' for c in key)
if __name__=='__main__':main()
