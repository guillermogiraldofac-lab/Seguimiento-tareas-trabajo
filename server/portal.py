"""Cuentas y módulos personales. Ningún dato real se incrusta en el portal público."""
import copy,datetime as dt,hashlib,re,secrets,urllib.parse,uuid
from zoneinfo import ZoneInfo
from engine import BOARDS,civil,settings,stamp,utcnow

def password_hash(password,salt):return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),600000).hex()
def mobile_password(value):
    digits=re.sub(r'\D','',str(value or ''))
    if len(digits)==12 and digits.startswith('57'):digits=digits[2:]
    if not re.fullmatch(r'3\d{9}',digits):raise ValueError('Registra un celular colombiano de 10 dígitos, con o sin +57.')
    return digits

def provision_accounts(store):
    result={'enabled':[],'pending':[]}
    with store.lock,store.connect() as c:
        c.execute('BEGIN IMMEDIATE');s,_=store.get(c)
        c.execute('CREATE TABLE IF NOT EXISTS account_directory(person_id TEXT PRIMARY KEY, username TEXT NOT NULL, fingerprint TEXT NOT NULL)')
        if not s:return result
        people=s.get('people',[]);emails={}
        for p in people:
            email=str(p.get('email','')).strip().casefold()
            if email and p.get('active',True):emails[email]=emails.get(email,0)+1
        for p in people:
            pid=p['id'];email=str(p.get('email','')).strip().casefold()
            if not p.get('active',True):c.execute('UPDATE users SET active=0 WHERE person_id=?',(pid,));continue
            try:
                if not str(p.get('name','')).strip() or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email):raise ValueError('Falta nombre o correo válido.')
                phone=mobile_password(p.get('whatsapp'));board=p.get('board');role=p.get('role','member')
                if role not in ['head','member','supervisor'] or board not in BOARDS or (role=='supervisor')!=(pid=='SUP') or (pid!='SUP' and board not in ['IC','ID','GT','SP']):raise ValueError('Rol o dependencia inválidos.')
                if emails[email]!=1:raise ValueError('El correo está repetido en el directorio.')
                old=c.execute('SELECT * FROM users WHERE person_id=?',(pid,)).fetchone();collision=c.execute('SELECT person_id FROM users WHERE username=?',(email,)).fetchone()
                if collision and collision['person_id']!=pid:raise ValueError('El correo ya pertenece a otra cuenta.')
                fingerprint=hashlib.sha256((email+'|'+phone).encode()).hexdigest();link=c.execute('SELECT * FROM account_directory WHERE person_id=?',(pid,)).fetchone()
                if not old or not link or link['fingerprint']!=fingerprint:
                    salt=secrets.token_hex(16)
                    if old:c.execute('DELETE FROM sessions WHERE username=?',(old['username'],));c.execute('DELETE FROM users WHERE person_id=?',(pid,))
                    c.execute('INSERT INTO users VALUES(?,?,?,?,?,?,1)',(email,salt,password_hash(phone,salt),role,board,pid))
                else:c.execute('UPDATE users SET role=?,board=?,active=1 WHERE person_id=?',(role,board,pid))
                c.execute('INSERT OR REPLACE INTO account_directory VALUES(?,?,?)',(pid,email,fingerprint));result['enabled'].append({'personId':pid,'email':email,'board':board,'role':role})
            except ValueError as err:
                c.execute('UPDATE users SET active=0 WHERE person_id=?',(pid,));result['pending'].append({'personId':pid,'reason':str(err)})
        ids={p['id'] for p in people}
        for row in c.execute('SELECT person_id FROM account_directory').fetchall():
            if row['person_id'] not in ids:c.execute('UPDATE users SET active=0 WHERE person_id=?',(row['person_id'],))
    return result

def can_read(user,t):
    if t.get('excluded'):return False
    if user['role']=='supervisor':return True
    b=t.get('board') or t.get('area');pid=user['person_id'];assigned=pid in t.get('assigneeIds',[])+t.get('participantIds',[])
    if b=='JC':return False
    if b=='GEN':return user['role']=='head' or assigned or t.get('audience')=='all_staff'
    if b!=user.get('board'):return False
    return user['role']=='head' or assigned

def portal_snapshot(store,user):
    s,rev=store.get()
    if not s:return {'tasks':[],'revision':rev,'me':{**user,'name':user['username']},'boardName':BOARDS.get(user['board'],''),'today':utcnow().date().isoformat()}
    person=next((p for p in s.get('people',[]) if p['id']==user['person_id']),{})
    tasks=copy.deepcopy([t for t in s['tasks'] if can_read(user,t)])
    return {'tasks':tasks,'revision':rev,'me':{**user,'name':person.get('name',user['username'])},'boardName':BOARDS.get(user['board'],''),'today':utcnow().astimezone(ZoneInfo(settings(s)['timezone'])).date().isoformat()}

def required(payload,key):
    v=str(payload.get(key,'')).strip()
    if not v:raise ValueError('Completa: '+key)
    if len(v)>8000:raise ValueError('Texto demasiado largo.')
    return v

def valid_url(value):
    p=urllib.parse.urlparse(value)
    return p.scheme in ['http','https'] and bool(p.hostname)

def mutate(store,user,payload):
    with store.lock:
        s,rev=store.get()
        if payload.get('revision')!=rev:raise RuntimeError('revision_conflict')
        t=next((t for t in s['tasks'] if t['id']==payload.get('taskId')),None)
        if not t or not can_read(user,t):raise PermissionError('La tarea no pertenece a tu módulo.')
        action=payload.get('action');now=stamp();today=utcnow().astimezone(ZoneInfo(settings(s)['timezone'])).date().isoformat();actor=user['person_id'];entry=''
        if t.get('status') in ['Completada','Cancelada'] and action not in ['comment']:raise ValueError('La tarea está cerrada.')
        if action=='progress':
            if t.get('status')=='Por confirmar':
                if payload.get('confirmPending') is not True:raise ValueError('Confirma primero que esta actividad sigue pendiente.')
                t['status']='Pendiente';t['sourceVerified']=True;t['sourceReview']='Pendiente confirmada al registrar seguimiento'
            raw=payload.get('percent')
            try:percent=float(raw)
            except (TypeError,ValueError):raise ValueError('Avance inválido.')
            if raw in [None,''] or not 0<=percent<=100:raise ValueError('El avance debe estar entre 0 y 100.')
            text=required(payload,'text');nxt=required(payload,'next');on=payload.get('reportedOn') or today;civil(on)
            if on>today or any((u.get('reportedOn') or u.get('at','')[:10])>on for u in t.get('updates',[])):raise ValueError('Fecha futura o anterior al último avance.')
            status=payload.get('status','En proceso')
            if status not in ['Pendiente','En proceso','Bloqueada']:raise ValueError('El cierre requiere aprobación del supervisor.')
            if t['status']=='En revisión de cierre':raise ValueError('El supervisor debe resolver el cierre pendiente.')
            start=payload.get('actualStart') or t.get('executionStartedOn')
            if start:
                civil(start)
                if start>on:raise ValueError('El inicio real no puede ser posterior al avance.')
            if status=='Bloqueada':
                review=required(payload,'blockReview');civil(review)
                t['block']={'reason':required(payload,'blockReason'),'owner':required(payload,'blockOwner'),'review':review}
            else:t['block']=None
            old_status=t['status'];previous=t.get('reported');delta=percent-previous if isinstance(previous,(int,float)) else None
            if old_status!=status:
                t.setdefault('statusEvents',[]).append({'from':old_status,'to':status,'on':on,'at':now,'actor':actor});t['statusChangedOn']=on
            if start:t['executionStartedOn']=start
            elif status=='En proceso' and not t.get('executionStartedOn'):t['executionStartedOn']=on
            t.update(status=status,reported=percent,updated=on,nextAction=nxt)
            t.setdefault('updates',[]).insert(0,{'id':str(uuid.uuid4()),'percent':percent,'previousPercent':previous,'delta':delta,'text':text,'next':nxt,'actor':actor,'at':now,'reportedOn':on,'status':status})
            entry=f'{percent:g} %. {text}'
        elif action=='comment':
            kind=payload.get('kind','comment')
            if kind not in ['comment','question']:raise ValueError('Tipo de comentario inválido.')
            text=required(payload,'message');t.setdefault('comments',[]).append({'id':str(uuid.uuid4()),'authorId':actor,'authorName':user.get('name',user['username']),'kind':kind,'message':text,'at':now});entry='Retroalimentación: '+text
        elif action=='ack':t.update(acknowledgedAt=now,acknowledgedBy=actor);entry='Recepción confirmada'
        elif action=='evidence':
            check=next((c for c in t.get('checks',[]) if c['id']==payload.get('checkId')),None);link=required(payload,'evidence')
            if not check or not valid_url(link):raise ValueError('Control o enlace de evidencia inválido.')
            check['evidence']=link;check['status']='pending';entry='Evidencia actualizada; pendiente de revisión'
        elif action=='date':
            if t['status']=='Por confirmar':raise ValueError('Confirma y registra el primer avance antes de solicitar fecha.')
            if any(r.get('status')=='Pendiente' for r in t.get('dateRequests',[])):raise ValueError('Ya hay una solicitud de fecha pendiente.')
            proposed=required(payload,'proposed');civil(proposed)
            if proposed==t.get('due') or (t.get('start') and proposed<t['start']):raise ValueError('La propuesta debe ser distinta y no anterior al inicio previsto.')
            fields={k:required(payload,k) for k in ['reason','justification','observation','impact','corrective']}
            t.setdefault('dateRequests',[]).insert(0,{**fields,'id':str(uuid.uuid4()),'proposed':proposed,'previous':t.get('due'),'version':t.get('dateVersion',1),'status':'Pendiente','actor':actor,'at':now});entry='Fecha solicitada: '+proposed
        elif action=='closure':
            if t['status'] in ['Por confirmar','En revisión de cierre']:raise ValueError('La actividad aún no permite otra solicitud de cierre.')
            if not t.get('checks') or any(c.get('required') and c.get('status')!='approved' for c in t['checks']):raise ValueError('Falta aprobar un punto de control obligatorio.')
            evidence=required(payload,'evidence');result=required(payload,'result')
            if not valid_url(evidence):raise ValueError('Enlace de evidencia inválido.')
            old=t['status'];t['closure']={'result':result,'evidence':evidence,'requestedBy':actor,'at':now};t['status']='En revisión de cierre';t['statusChangedOn']=today;t.setdefault('statusEvents',[]).append({'from':old,'to':t['status'],'on':today,'at':now,'actor':actor});entry='Cierre solicitado: '+result
        else:raise ValueError('Acción no admitida en el módulo personal.')
        t.setdefault('history',[]).insert(0,{'actor':actor,'at':now,'action':{'progress':'Seguimiento actualizado','date':'Solicitud de fecha','closure':'Cierre solicitado'}.get(action,entry),'detail':entry})
        store.save(s,rev,user['username']);return portal_snapshot(store,user)
