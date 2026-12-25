import {fileURLToPath} from 'node:url';
import {mkdir} from 'node:fs/promises';
const {chromium}=await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
import assert from 'node:assert/strict';
import {writeFile} from 'node:fs/promises';
const root=fileURLToPath(new URL('../',import.meta.url)).replace(/\/$/,'');
const artifacts=root+'/work/ui-results';
await mkdir(artifacts,{recursive:true});
const browser=await chromium.launch({headless:true,channel:'chrome'});
const page=await browser.newPage({viewport:{width:1480,height:1050},locale:'es-ES',timezoneId:'America/Bogota'});
const errors=[];page.on('pageerror',e=>errors.push(e.message));
const log=[];
const snapshot=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('nexo-governance-demo-v2')));
const nav=async name=>{await page.locator(`.navbtn[data-id="${name}"]`).click();};
try{
 await page.goto('file://'+root+'/index.html');await page.getByRole('heading',{name:'Resumen ejecutivo',exact:true}).waitFor();
 await page.screenshot({path:artifacts+'/vista-dashboard.png',fullPage:true});
 for(const v of ['boards','activities','matrix','mit','kanban','projects','approvals','notifications','backlog','docs','dashboard']){await nav(v);assert.ok(await page.locator('#page-content').innerText());}
 log.push('Navegación: once vistas cargan sin errores JavaScript.');
 await nav('backlog');await page.locator('#epic-filter').selectOption('EIS');assert.equal(await page.locator('details.requirement').count(),7);await page.locator('details.requirement').first().locator('summary').click();assert.ok((await page.locator('details.requirement').first().innerText()).includes('Criterios de aceptación'));
 log.push('Backlog: filtro de Eisenhower muestra siete historias y despliega sus criterios.');
 await page.locator('#persona').selectOption('ID');await nav('activities');assert.equal(await page.locator('tbody tr').count(),5);
 await page.locator('[data-action="new"]').click();let f=page.locator('#new-task');await f.locator('[name=responsible]').fill('Responsable prueba');await f.locator('[name=title]').fill('Actividad piloto de validación UI');await f.locator('[name=deliverable]').fill('Informe de prueba verificable');await f.locator('[name=importanceReason]').fill('Valida el flujo de gobernanza');const original=await f.locator('[name=due]').inputValue();await f.getByRole('button',{name:'Crear actividad'}).click();let s=await snapshot();const created=s.tasks.find(t=>t.title==='Actividad piloto de validación UI');assert.equal(created.area,'ID');
 log.push('Rol: jefatura I+D ve cuatro actividades iniciales y la general; crea una nueva en su área.');
 await page.locator('[data-action="date-form"]').click();f=page.locator('[data-form=date-request]');await f.locator('[name=proposed]').fill('2027-12-31');for(const [key,val] of Object.entries({reason:'Cambio del plan de prueba',justification:'Se requiere otra validación',observation:'Se conserva la fecha inicial',impact:'Revisión adicional',corrective:'Reservar capacidad'}))await f.locator(`[name=${key}]`).fill(val);await f.getByRole('button',{name:'Registrar solicitud'}).click();s=await snapshot();assert.equal(s.tasks.find(t=>t.id===created.id).due,original);await page.locator('[data-action=close]').click();
 await page.locator('#persona').selectOption('SUP');await nav('approvals');await page.locator(`[data-action=detail][data-id="${created.id}"]`).click();f=page.locator('[data-form=date-decision]');await f.locator('[name=note]').fill('Impacto y acción revisados');await f.locator('[value=approve]').click();s=await snapshot();let t=s.tasks.find(t=>t.id===created.id);assert.equal(t.original,original);assert.equal(t.due,'2027-12-31');assert.equal(t.reprogrammed,1);
 log.push('Fechas: solicitud no cambia vigente; aprobación conserva original, cambia vigente y aumenta contador.');
 await page.locator('[data-action=close-form]').click();f=page.locator('[data-form=close-request]');await f.locator('[name=result]').fill('Resultado de prueba');await f.locator('[name=evidence]').fill('https://example.org/evidencia');await f.getByRole('button',{name:'Enviar a revisión'}).click();assert.match(await page.locator('#toast').innerText(),/Falta aprobar/);s=await snapshot();assert.equal(s.tasks.find(t=>t.id===created.id).status,'Pendiente');await page.locator('[data-action=close]').click();
 await nav('activities');await page.locator(`.tasktitle[data-id="${created.id}"]`).click();
 for(let i=0;i<4;i++){f=page.locator(`[data-form=check][data-index="${i}"]`);await f.locator('[name=evidence]').fill(`https://example.org/control-${i}`);await f.getByRole('button',{name:'Guardar evidencia'}).click();await page.locator(`[data-action=approve-control][data-id="${created.id}|${i}"]`).click();}
 s=await snapshot();assert.ok(s.tasks.find(t=>t.id===created.id).checks.every(c=>c.status==='approved'));
 await page.locator('[data-action=close-form]').click();f=page.locator('[data-form=close-request]');await f.locator('[name=result]').fill('Resultado final de prueba');await f.locator('[name=evidence]').fill('https://example.org/evidencia-final');await f.getByRole('button',{name:'Enviar a revisión'}).click();f=page.locator('[data-form=close-decision]');await f.locator('[name=note]').fill('Controles y evidencia revisados');await f.locator('[value=approve]').click();s=await snapshot();assert.equal(s.tasks.find(t=>t.id===created.id).status,'Completada');
 log.push('Cierre: bloquea sin controles; cuatro aprobaciones permiten solicitar cierre y el supervisor completa.');
 await page.locator('[data-action=close]').click();await nav('matrix');await page.locator('.tasktitle[data-id="ID-002"]').click();await page.locator('[data-action=add-mit-form]').click();f=page.locator('[data-form=add-mit]');await f.locator('[name=result]').fill('Cuarto resultado que debe rechazarse');await f.getByRole('button',{name:'Agregar MIT'}).click();assert.match(await page.locator('#toast').innerText(),/tres MIT/);await page.locator('[data-action=close]').click();
 log.push('MIT: rechaza una cuarta selección importante en un plan que ya tiene tres.');
 await nav('notifications');await page.locator('#notification-preview').getByRole('button',{name:'Ver mensaje'}).click();await page.locator('[data-action=record-simulation]').click();s=await snapshot();assert.equal(s.notifications[0].status,'Simulada');
 log.push('Notificaciones: vista previa registra solo una simulación identificada, sin red externa.');
 await page.reload();await page.getByRole('heading',{name:'Resumen ejecutivo',exact:true}).waitFor();s=await snapshot();assert.equal(s.tasks.find(t=>t.id===created.id).status,'Completada');
 log.push('Persistencia: conserva aprobación y cierre al recargar el navegador.');
 await page.setViewportSize({width:390,height:844});await page.screenshot({path:artifacts+'/vista-movil.png',fullPage:true});assert.ok(await page.locator('.navbtn[data-id=mit]').isVisible());
 log.push('Adaptación móvil: navegación y resumen visibles a 390 px.');
 assert.deepEqual(errors,[]);console.log(JSON.stringify({passed:log.length,checks:log,pageErrors:errors},null,2));
 await writeFile(artifacts+'/web-test-result.json',JSON.stringify({passed:log.length,checks:log,pageErrors:errors},null,2));
}finally{await browser.close();}
