import {todayLocal,dayNumber,daysBetween,addDays,openTask,progress,STATES} from './domain.mjs';

export function reportDay(report){const parsed=report.at?new Date(report.at):null;const raw=report.reportedOn||(parsed&&!Number.isNaN(parsed.getTime())?todayLocal(parsed):null);try{dayNumber(raw);return raw;}catch{return null;}}
export function datedReports(t){return (t.updates||[]).slice().reverse().filter(r=>reportDay(r)&&Number.isFinite(r.percent)).sort((a,b)=>reportDay(a).localeCompare(reportDay(b))||(a.at||'').localeCompare(b.at||''));}
export function actualStart(t){if(t.executionStartedOn)return t.executionStartedOn;const event=(t.statusEvents||[]).find(e=>e.to==='En proceso');return event?.on||event?.at?.slice(0,10)||null;}
export function recordStatus(t,previous,next,actor,on=todayLocal()){
  if(previous===next)return;
  dayNumber(on);
  t.statusEvents ||= [];
  t.statusEvents.push({from:previous,to:next,on,at:new Date().toISOString(),actor});
  if(next==='En proceso'&&!actualStart(t))t.executionStartedOn=on;
  t.statusChangedOn=on;
}
export function trackingMetrics(t,today=todayLocal()){
  const reports=datedReports(t),last=reports.at(-1),prior=reports.at(-2),started=actualStart(t);
  const closed=t.status==='Completada';const canceled=t.status==='Cancelada';const unverified=t.status==='Por confirmar';
  const end=closed?t.closedAt:canceled?(t.canceledOn||(t.statusEvents||[]).filter(e=>e.to==='Cancelada').at(-1)?.on||null):today;
  const elapsed=started&&end?Math.max(0,daysBetween(started,end)):null;
  const lastDay=last?reportDay(last):null;
  const reportAge=lastDay?Math.max(0,daysBetween(lastDay,today)):null;
  const current=Number.isFinite(t.reported)?t.reported:null;
  const delta=last&&Number.isFinite(last.delta)?last.delta:last&&prior?last.percent-prior.percent:last&&Number.isFinite(last.previousPercent)?last.percent-last.previousPercent:null;
  const since=t.statusChangedOn||(t.statusEvents||[]).at(-1)?.on||null;
  const stateDays=since?Math.max(0,daysBetween(since,today)):null;
  const dueDays=t.due?daysBetween(today,t.due):null;
  const overdue=openTask(t)&&dueDays!==null&&dueDays<0;
  const lateDays=closed&&t.due&&t.closedAt?Math.max(0,daysBetween(t.due,t.closedAt)):overdue?-dueDays:0;
  const active=['En proceso','Bloqueada','En revisión de cierre'].includes(t.status);
  const freshnessBase=lastDay||started;
  const stale=active&&freshnessBase?daysBetween(freshnessBase,today)>=7:false;
  let lastImprovement=null;
  for(let i=0;i<reports.length;i++){
    const r=reports[i];const base=i?reports[i-1].percent:r.previousPercent;
    if(Number.isFinite(base)&&r.percent>base)lastImprovement=reportDay(r);
  }
  const improvementBase=lastImprovement||(reports.length>=2?reportDay(reports[0]):null);
  const noEvolution=active&&improvementBase?daysBetween(improvementBase,today)>=7:false;
  let health='Al día';
  if(unverified)health='Por validar';else if(canceled)health='Cancelada';else if(closed)health=lateDays?'Cerrada fuera de plazo':'Completada';
  else if(overdue)health='Vencida';else if(t.status==='Bloqueada')health='Bloqueada';else if(stale||noEvolution)health='Sin evolución reciente';else if(!t.due)health='Sin plazo';else if(dueDays<=5)health='Próxima a vencer';
  return {current,verified:progress(t),started,elapsed,stateDays,lastDay,reportAge,delta,overdue,lateDays,dueDays,stale,noEvolution,lastImprovement,health,unverified,closed,canceled,reports};
}
export function trackingSummary(tasks,today=todayLocal()){
  const live=tasks.filter(t=>!t.excluded),valid=live.filter(t=>!['Por confirmar','Cancelada'].includes(t.status));
  const metrics=valid.map(t=>({t,m:trackingMetrics(t,today)}));
  const dueCohort=valid.filter(t=>t.due&&daysBetween(t.due,today)>0);
  const onTime=dueCohort.filter(t=>t.status==='Completada'&&t.closedAt&&daysBetween(t.closedAt,t.due)>=0);
  const reported=valid.filter(t=>Number.isFinite(t.reported));
  return {total:live.length,valid:valid.length,unverified:live.filter(t=>t.status==='Por confirmar').length,open:valid.filter(openTask).length,
    completed:valid.filter(t=>t.status==='Completada').length,inProgress:valid.filter(t=>t.status==='En proceso').length,
    overdue:metrics.filter(x=>x.m.overdue).length,blocked:valid.filter(t=>t.status==='Bloqueada').length,
    stale:metrics.filter(x=>x.m.stale||x.m.noEvolution).length,withoutStart:valid.filter(t=>['En proceso','Bloqueada','En revisión de cierre'].includes(t.status)&&!actualStart(t)).length,
    withoutDue:valid.filter(t=>openTask(t)&&!t.due).length,withoutReport:valid.filter(t=>openTask(t)&&!datedReports(t).length).length,
    reportCount:reported.length,avgReported:reported.length?reported.reduce((n,t)=>n+t.reported,0)/reported.length:null,
    executionCount:metrics.filter(x=>x.m.elapsed!==null&&openTask(x.t)).length,
    avgElapsed:(()=>{const a=metrics.filter(x=>x.m.elapsed!==null&&openTask(x.t));return a.length?a.reduce((n,x)=>n+x.m.elapsed,0)/a.length:null;})(),
    dueCohort:dueCohort.length,onTime:onTime.length,compliance:dueCohort.length?onTime.length/dueCohort.length*100:null,
    statuses:Object.fromEntries(STATES.map(s=>[s,live.filter(t=>t.status===s).length]))};
}
export function activitySeries(tasks,today=todayLocal(),days=14){
  return Array.from({length:days},(_,i)=>{const day=addDays(today,i-days+1);let count=0,improvements=0;
    for(const t of tasks.filter(t=>!t.excluded))for(const r of datedReports(t))if(reportDay(r)===day){count++;if(Number.isFinite(r.delta)&&r.delta>0)improvements++;}
    return {day,count,improvements};
  });
}
export function applyProgress(t,payload,actor,tasks,today=todayLocal()){
  const clone=structuredClone(t);
  if(clone.status==='Por confirmar'){
    if(!payload.confirmPending)throw Error('Confirma que la actividad sigue pendiente antes de actualizarla.');
    clone.status='Pendiente';clone.sourceVerified=true;clone.sourceReview='Pendiente confirmada al registrar seguimiento';
  }
  if(!openTask(clone))throw Error('La actividad está cerrada.');
  const percent=Number(payload.percent);
  if(payload.percent===''||!Number.isFinite(percent)||percent<0||percent>100)throw Error('El avance debe estar entre 0 y 100 %.');
  if(!payload.text?.trim()||!payload.next?.trim())throw Error('Describe qué avanzó y cuál es la próxima acción.');
  const on=payload.reportedOn||today;dayNumber(on);
  if(daysBetween(on,today)<0)throw Error('La fecha del avance no puede estar en el futuro.');
  const latest=datedReports(clone).at(-1);if(latest&&reportDay(latest)>on)throw Error('El avance no puede ser anterior al último reporte.');
  const selectedStart=payload.actualStart||actualStart(clone);
  if(selectedStart){dayNumber(selectedStart);if(daysBetween(selectedStart,on)<0)throw Error('El inicio real no puede ser posterior al avance.');}
  const next=payload.status||clone.status;
  if(!['Pendiente','En proceso','Bloqueada','En revisión de cierre'].includes(next))throw Error('Usa el flujo de cierre para completar la actividad.');
  if(clone.status==='En revisión de cierre'&&next!==clone.status)throw Error('Resuelve primero la solicitud de cierre pendiente.');
  if(next==='En revisión de cierre'&&clone.status!==next)throw Error('Solicita el cierre con evidencia desde el detalle.');
  // El registro de hechos no impide declarar carga real; el tablero permite revisar la capacidad.
  clone.capacityWarning=next==='En proceso'&&tasks.filter(x=>x.id!==clone.id&&!x.excluded&&x.responsible===clone.responsible&&x.status==='En proceso').length>=3;
  if(next==='Bloqueada'){
    if(!payload.blockReason?.trim()||!payload.blockOwner?.trim()||!payload.blockReview)throw Error('Indica causa, responsable y próxima revisión del bloqueo.');
    dayNumber(payload.blockReview);
    clone.block={reason:payload.blockReason,owner:payload.blockOwner,review:payload.blockReview};
  }else if(next!=='En revisión de cierre')clone.block=null;
  const previousStatus=clone.status;
  recordStatus(clone,previousStatus,next,actor,on);clone.status=next;
  if(selectedStart)clone.executionStartedOn=selectedStart;
  if(next==='En proceso'&&!actualStart(clone))clone.executionStartedOn=on;
  const previousPercent=Number.isFinite(clone.reported)?clone.reported:null;
  const delta=previousPercent===null?null:percent-previousPercent;
  const entry={id:crypto.randomUUID(),percent,previousPercent,delta,text:payload.text.trim(),next:payload.next.trim(),actor,at:new Date().toISOString(),reportedOn:on,status:next};
  clone.updates ||= [];clone.updates.unshift(entry);clone.reported=percent;clone.updated=on;clone.nextAction=payload.next.trim();
  clone.history ||= [];clone.history.unshift({actor,at:entry.at,action:'Seguimiento actualizado',detail:`${percent} %${delta===null?'':` (${delta>=0?'+':''}${delta} puntos)`}. ${entry.text}`});
  return clone;
}
