import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {mkdir,writeFile} from 'node:fs/promises';
const {chromium}=await import(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=fileURLToPath(new URL('../',import.meta.url)).replace(/\/$/,'');
const artifacts=root+'/work/ui-results';await mkdir(artifacts,{recursive:true});
const browser=await chromium.launch({headless:true,channel:'chrome'});
const page=await browser.newPage({viewport:{width:1500,height:1100},locale:'es-ES'});
const errors=[];page.on('pageerror',e=>errors.push(e.message));
const log=[],key='nexo-governance-demo-v2';
const snapshot=()=>page.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);
const nav=async name=>{const el=page.locator(`.navbtn[data-id="${name}"]`);if(!await el.isVisible())await page.locator(".navextra summary").click();await el.click();};
const offset=async n=>page.evaluate(n=>{const d=new Date();d.setDate(d.getDate()+n);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;},n);
try{
  await page.goto('file://'+root+'/index.html');await page.getByRole('heading',{name:'Centro de control',exact:true}).waitFor();
  assert.equal(await page.locator('.metriccard').count(),6);assert.equal(await page.locator('.depchartrow').count(),6);assert.equal(await page.locator('.reportcolumn').count(),14);
  await page.screenshot({path:artifacts+'/vista-dashboard.png',fullPage:true});log.push('Dashboard con seis indicadores, dependencias, estados y actividad histórica de ejemplo.');
  for(const v of ['boards','activities','matrix','mit','kanban','timeline','projects','approvals','notifications','backlog','docs','dashboard']){await nav(v);assert.ok(await page.locator('#page-content').innerText());}
  log.push('Doce vistas navegables sin errores JavaScript.');
  await page.locator('[data-action=new]').first().click();let f=page.locator('[data-form=monitor-new]');await f.locator('[name=title]').fill('Tarea de validación de seguimiento');await f.locator('[name=responsible]').fill('Responsable de prueba');await f.locator('[name=board]').selectOption('SP');await f.locator('.formextra summary').click();await f.locator('[name=status]').selectOption('En proceso');await f.locator('[name=actualStart]').fill(await offset(-10));await f.locator('[name=due]').fill(await offset(-1));await f.locator('[name=percent]').fill('10');await f.locator('[name=observations]').fill('Registro inicial de prueba.');await f.locator('button[type=submit]').click();let s=await snapshot(),t=s.tasks.find(t=>t.title==='Tarea de validación de seguimiento');assert.ok(t);assert.equal(t.status,'En proceso');assert.equal(t.updates.length,1);assert.ok((await page.locator('.tasktracking').innerText()).includes('10 días'));log.push('Crear tarea registra responsable, dependencia, inicio real y avance inicial.');
  await page.locator('#dialog [data-action=monitor-progress]').click();f=page.locator('[data-form=monitor-update]');await f.locator('[name=percent]').fill('35');await f.locator('[name=text]').fill('Resultado intermedio entregado.');await f.locator('[name=next]').fill('Validar el entregable final.');await f.locator('button[type=submit]').click();s=await snapshot();t=s.tasks.find(x=>x.id===t.id);assert.equal(t.updates[0].delta,25);assert.equal(await page.locator('.progresschart circle').count(),2);log.push('La actualización conserva dos reportes, muestra +25 puntos y dibuja evolución.');
  await page.locator('[data-action=close]').click();await nav('dashboard');await page.locator('[data-action=monitor-board][data-id=SP]').click();await page.locator('#monitor-risk').selectOption('late');assert.equal(await page.locator('.trackingtable tbody tr').count(),1);log.push('Gráficas y filtros por dependencia y situación conducen al detalle correcto.');
  await page.locator('[data-action=monitor-clear]').first().click();await nav('timeline');assert.ok((await page.locator('.gantt').innerText()).includes('10 días'));log.push('Cronograma distingue ejecución real, plan y plazo.');
  await nav('approvals');await page.locator('.tasktitle[data-id=IC-007]').click();f=page.locator('[data-form=close-decision]');await f.locator('[name=note]').fill('Evidencias de demostración verificadas.');await f.locator('[value=approve]').click();s=await snapshot();assert.equal(s.tasks.find(t=>t.id==='IC-007').status,'Completada');await page.locator('[data-action=close]').click();log.push('El cierre con controles y evidencia sigue requiriendo aprobación.');
  await page.reload();await page.getByRole('heading',{name:'Centro de control',exact:true}).waitFor();s=await snapshot();assert.equal(s.tasks.find(x=>x.id===t.id).reported,35);log.push('Datos y evolución persisten al recargar.');
  await page.locator('#persona').selectOption('SP');await nav('boards');assert.equal(await page.locator('[data-board]').count(),2);assert.equal(await page.locator('[data-board=JC]').count(),0);log.push('La vista de Planeación conserva su área y Generales.');
  await page.locator('#persona').selectOption('SUP');await nav('dashboard');await page.setViewportSize({width:390,height:844});const dimensions=await page.evaluate(()=>({screen:innerWidth,body:document.documentElement.scrollWidth}));assert.ok(dimensions.body<=dimensions.screen,JSON.stringify(dimensions));await page.screenshot({path:artifacts+'/vista-movil.png',fullPage:true});log.push('Tablero de 390 px sin desbordamiento de página.');
  assert.deepEqual(errors,[]);await writeFile(artifacts+'/resultados.json',JSON.stringify({passed:log.length,checks:log,pageErrors:errors},null,2));console.log(JSON.stringify({passed:log.length,checks:log},null,2));
}finally{await browser.close();}
