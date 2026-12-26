import {todayLocal,daysBetween,openTask} from './domain.mjs';
export const STAFFING={IC:4,ID:15,GT:4,SP:1};
export const PRIORITIES=['Crítica','Alta','Media','Baja'];
export function initializeOffice(s,zone='UTC'){
  s.people ||= [];
  for(const [board,count] of Object.entries(STAFFING))for(let i=1;i<=count;i++){
    const id=board+'-'+String(i).padStart(2,'0');
    if(!s.people.some(p=>p.id===id))s.people.push({id,board,name:'',email:'',whatsapp:'',whatsappConsent:false,active:true,role:'member'});
  }
  if(!s.people.some(p=>p.id==='SUP'))s.people.push({id:'SUP',board:'JC',name:'',email:'',whatsapp:'',whatsappConsent:false,active:true,role:'supervisor'});
  s.officeSettings={notificationsEnabled:false,channels:['email','whatsapp'],daysBefore:5,dailyHour:'08:00',weeklyDay:1,timezone:zone,sender:'office',includeSupervisor:true,weeklyIncludeEmpty:true,whatsappMode:'app',emailMode:'server',generalEmailTogether:true,...s.officeSettings};
  for(const t of s.tasks){
    t.assigneeIds ||= [];t.participantIds ||= [];t.comments ||= [];
    if(!t.assignedOn){const h=(t.history||[]).filter(h=>['Tarea creada','Creación'].includes(h.action)).sort((a,b)=>(a.at||'').localeCompare(b.at||''))[0];if(h?.at)t.assignedOn=h.at.slice(0,10);}
  }
  return s;
}
export function assignmentAge(t,today=todayLocal()){return t.assignedOn?Math.max(0,daysBetween(t.assignedOn,today)):null;}
export function approvedMoves(t){return (t.dateRequests||[]).filter(r=>r.status==='Aprobada'&&r.previous&&r.proposed);}
export function extendedDays(t){return approvedMoves(t).reduce((n,r)=>n+Math.max(0,daysBetween(r.previous,r.proposed)),0);}
export function pendingResponse(t){return (t.comments||[]).filter(c=>c.kind==='question'&&!c.resolvedAt).length;}
export function taskActors(t,people,includeSupervisor=true){
  const active=people.filter(p=>p.active&&p.name.trim());
  if((t.board||t.area)==='JC')return active.filter(p=>p.id==='SUP');
  if((t.board||t.area)==='GEN')return active.filter(p=>p.role==='head'||includeSupervisor&&p.id==='SUP');
  const ids=new Set([...(t.assigneeIds||[]),...(t.participantIds||[])]);
  for(const p of active)if(p.role==='head'&&p.board===(t.board||t.area))ids.add(p.id);
  if(includeSupervisor)ids.add('SUP');
  if((t.board||t.area)==='GEN'&&t.audience==='all_staff')for(const p of active)ids.add(p.id);
  return active.filter(p=>ids.has(p.id)&&(p.id==='SUP'||p.board===(t.board||t.area)));
}
export function officeMetrics(tasks,today=todayLocal()){
  const valid=tasks.filter(t=>!t.excluded&&!['Por confirmar','Cancelada'].includes(t.status));
  const ages=valid.filter(t=>openTask(t)&&t.assignedOn).map(t=>assignmentAge(t,today));
  return {assignedKnown:valid.filter(t=>t.assignedOn).length,withoutAssignment:valid.filter(t=>!t.assignedOn).length,
    moved:valid.filter(t=>(t.reprogrammed||0)>0).length,moves:valid.reduce((n,t)=>n+(t.reprogrammed||0),0),extendedDays:valid.reduce((n,t)=>n+extendedDays(t),0),
    missingPriority:valid.filter(t=>!PRIORITIES.includes(t.priority)).length,averageAge:ages.length?ages.reduce((a,b)=>a+b,0)/ages.length:null,
    pendingAcknowledgment:valid.filter(t=>openTask(t)&&!t.acknowledgedAt).length,questions:valid.reduce((n,t)=>n+pendingResponse(t),0)};
}
export function messageMetadata(t,today=todayLocal()){
  const age=assignmentAge(t,today);
  return `${t.id}: ${t.title}. Prioridad: ${t.priority||'Sin priorizar'}. Asignada: ${t.assignedOn||'Sin registrar'}${age===null?'':` (hace ${age} días)`}. Plazo: ${t.due||'Por definir'}. Reprogramaciones aprobadas: ${t.reprogrammed||0}. Estado: ${t.status}. Avance: ${Number.isFinite(t.reported)?t.reported+' %':'Sin reporte'}. Próxima acción: ${t.nextAction||'Por registrar'}.`;
}
