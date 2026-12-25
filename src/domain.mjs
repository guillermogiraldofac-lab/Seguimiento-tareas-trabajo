export const AREAS = {ID:'Investigación y Desarrollo', IC:'Ingeniería Concurrente', GT:'Gestión Tecnológica', SP:'Sección Planeación'};
export const BOARDS = {...AREAS, GEN:'Tareas generales', JC:'Jefe del Centro'};
export const STATES = ['Por confirmar','Pendiente','En proceso','Bloqueada','En revisión de cierre','Completada','Cancelada'];
export function todayLocal(now = new Date()) { return `${now.getFullYear()}-${String(now.getMonth()+1).padStart(2,'0')}-${String(now.getDate()).padStart(2,'0')}`; }
export function dayNumber(value) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value || '')) throw Error('Fecha inválida. Usa AAAA-MM-DD.');
  const [y,m,d] = value.split('-').map(Number);const date=new Date(Date.UTC(y,m-1,d));
  if(date.toISOString().slice(0,10)!==value)throw Error('La fecha no existe.');
  return Math.floor(date.getTime()/86400000);
}
export function daysBetween(from,to){return dayNumber(to)-dayNumber(from);}
export function addDays(value,days){return new Date((dayNumber(value)+days)*86400000).toISOString().slice(0,10);}
export function openTask(t){return !t.excluded&&!['Por confirmar','Completada','Cancelada'].includes(t.status);}
export function quadrant(t,today,threshold=3){if(typeof t.important!=='boolean'||!t.due)return 'SC';return t.important ? (daysBetween(today,t.due)<=threshold?'Q1':'Q2') : (daysBetween(today,t.due)<=threshold?'Q3':'Q4');}
export function progress(t){if(t.status==='Completada')return 100;if(!t.checks?.length)return null;return Math.min(99,t.checks.filter(c=>c.status==='approved').reduce((sum,c)=>sum+c.weight,0));}
export function validURL(value){try {const u=new URL(value);return ['https:','http:'].includes(u.protocol)&&!!u.hostname;}catch{return false;}}
export function canAccess(persona,t){const board=t.board||t.area;return persona==='SUP'||persona===board||board==='GEN';}
export function audit(t,actor,action,detail){t.history ||= [];t.history.unshift({at:new Date().toISOString(),actor,action,detail});}
export function trackStateChange(t,from,to,actor,on=todayLocal()){
  if(from===to)return;
  t.statusEvents ||= [];
  if(to==='En proceso'&&!t.executionStartedOn&&!t.statusEvents.some(e=>e.to==='En proceso'))t.executionStartedOn=on;
  t.statusEvents.push({from,to,on,at:new Date().toISOString(),actor});t.statusChangedOn=on;
}
export function requestDate(t,payload,actor){
  if(!openTask(t))throw Error('La actividad está cerrada.');
  if(t.dateRequests.some(r=>r.status==='Pendiente'))throw Error('Ya hay una solicitud pendiente.');
  dayNumber(payload.proposed);
  if(payload.proposed===t.due||(t.start&&daysBetween(t.start,payload.proposed)<0))throw Error('La propuesta debe ser distinta y posterior o igual al inicio.');
  for(const k of ['reason','justification','observation','impact','corrective'])if(!payload[k]?.trim())throw Error('Completa motivo, justificación, observación, impacto y acción correctiva.');
  t.dateRequests.unshift({...payload,id:globalThis.crypto.randomUUID(),previous:t.due,version:t.dateVersion,status:'Pendiente',actor,at:new Date().toISOString()});
  audit(t,actor,'Solicitud de fecha',`${t.due} → ${payload.proposed}. ${payload.justification}`);
}
export function decideDate(t,id,approve,actor,note){
  if(actor!=='SUP')throw Error('Solo el supervisor puede decidir.');
  const r=t.dateRequests.find(r=>r.id===id);if(!r||r.status!=='Pendiente')throw Error('Solicitud ya resuelta o inexistente.');
  if(r.version!==t.dateVersion||r.previous!==t.due)throw Error('Conflicto de versión. Recarga la actividad.');
  if(!note?.trim())throw Error('Registra la observación de la decisión.');
  if(!openTask(t))throw Error('No se reprograma una actividad cerrada.');
  if(approve){t.due=r.proposed;t.dateVersion++;if(r.previous)t.reprogrammed++;}
  Object.assign(r,{status:approve?'Aprobada':'Rechazada',decisionNote:note,decidedBy:actor,decidedAt:new Date().toISOString()});
  audit(t,actor,approve?'Fecha aprobada':'Fecha rechazada',`${r.previous} → ${r.proposed}. ${note}`);
}
export function requestClose(t,actor,result,evidence){
  if(!openTask(t)||t.status==='En revisión de cierre')throw Error('No se puede solicitar este cierre.');
  if(!t.checks.length||t.checks.some(c=>c.required&&c.status!=='approved'))throw Error('Falta aprobar un punto de control obligatorio.');
  if(!result?.trim()||!validURL(evidence))throw Error('Agrega resultado final y enlace http/https de evidencia.');
  t.closure={result,evidence,requestedBy:actor,at:new Date().toISOString()};trackStateChange(t,t.status,'En revisión de cierre',actor);t.status='En revisión de cierre';audit(t,actor,'Cierre solicitado',result);
}
export function decideClose(t,approve,actor,note){
  if(actor!=='SUP')throw Error('Solo el supervisor puede decidir el cierre.');
  if(t.status!=='En revisión de cierre'||!t.closure)throw Error('No hay cierre pendiente.');
  if(!note?.trim())throw Error('Registra la observación de revisión.');
  if(approve && (t.checks.some(c=>c.required&&c.status!=='approved')||!validURL(t.closure.evidence)))throw Error('Revisa controles y evidencia antes de aprobar.');
  trackStateChange(t,t.status,approve?'Completada':'En proceso',actor);t.status=approve?'Completada':'En proceso';t.closedAt=approve?todayLocal():null;
  t.closureHistory ||= [];t.closureHistory.unshift({...t.closure,approved:approve,note,by:actor,decidedAt:new Date().toISOString()});
  t.closure=null;audit(t,actor,approve?'Cierre aprobado':'Cierre devuelto',note);
}
export function addMIT(state,owner,date,task,result){
  if(!canAccess(owner,task)||!openTask(task))throw Error('Selecciona una actividad abierta de tu ámbito.');
  if(!task.important)throw Error('En esta demo las MIT deben ser importantes (Q1 o Q2).');
  if(!result?.trim())throw Error('Describe el resultado verificable de hoy.');
  const list=state.mits.filter(m=>m.owner===owner&&m.date===date&&m.status!=='Sustituida');
  if(list.length>=3)throw Error('Ya seleccionaste tres MIT para ese día.');
  if(list.some(m=>m.task===task.id))throw Error('Esa actividad ya es una MIT del día.');
  state.mits.push({id:globalThis.crypto.randomUUID(),owner,date,task:task.id,result,status:'Pendiente',order:list.length+1,at:new Date().toISOString()});
}
export function moveTask(t,next,actor,tasks,note='',blockedOwner='',review=''){
  if(!canAccess(actor,t))throw Error('No tienes acceso a esta área.');
  if(!['Pendiente','En proceso','Bloqueada'].includes(next)||!openTask(t)||t.status==='En revisión de cierre')throw Error('Usa el flujo de aprobación para cerrar, cancelar o resolver una revisión.');
  if(next==='En proceso'&&t.status!=='En proceso'&&tasks.filter(x=>x.id!==t.id&&x.responsible===t.responsible&&x.status==='En proceso').length>=3)throw Error('Se alcanzó el límite de tres tareas En proceso de ese responsable.');
  if(next==='Bloqueada'&&(!note.trim()||!blockedOwner.trim()||!review))throw Error('Indica causa, responsable de desbloqueo y próxima revisión.');
  if(next==='Bloqueada')dayNumber(review);
  const old=t.status;trackStateChange(t,old,next,actor);t.status=next;t.block=next==='Bloqueada'?{reason:note,owner:blockedOwner,review}:null;audit(t,actor,'Estado',`${old} → ${next}. ${note}`);
}
export function csvCell(value){const s=String(value??'');return '"'+(/^[=+@\-\t\r]/.test(s)?"'":'')+s.replaceAll('"','""')+'"';}
