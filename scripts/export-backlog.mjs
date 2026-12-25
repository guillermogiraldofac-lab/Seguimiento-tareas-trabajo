import {readFile,writeFile} from 'node:fs/promises';
import {csvCell} from '../src/domain.mjs';
const root=new URL('../',import.meta.url);
const data=JSON.parse(await readFile(new URL('data/backlog.json',root),'utf8'));
const ids=new Set(data.map(r=>r.id));
if(ids.size!==data.length||data.some(r=>r.dependencies.some(d=>!ids.has(d))))throw Error('IDs repetidos o dependencias inexistentes.');
const byId=new Map(data.map(r=>[r.id,r]));const visiting=new Set(),visited=new Set();
function visit(id){if(visiting.has(id))throw Error('Ciclo de dependencias: '+id);if(visited.has(id))return;visiting.add(id);for(const d of byId.get(id).dependencies)visit(d);visiting.delete(id);visited.add(id);}
for(const id of ids)visit(id);
const epics=[...new Set(data.map(r=>r.epic))];
const criteria=data.reduce((n,r)=>n+r.acceptance.length,0),tests=data.reduce((n,r)=>n+r.tests.length,0);
const md=['# Backlog de desarrollo — Cuatro áreas y seis cuadros',`\n${data.length} historias en ${epics.length} épicas; ${criteria} criterios y ${tests} casos de prueba especificados. P0 = MVP; P1 = siguiente entrega. El prototipo local no acredita backend ni integraciones productivas.`,
'\n## Uso y alcance\n\nSeparar este backlog de desarrollo de las tareas reales del centro. Respetar dependencias, incluso cuando una historia P1 sea habilitadora de una P0. Estimaciones y fechas por refinar con el equipo. Adjuntar evidencia de aceptación antes de dar una historia por terminada. La ampliación de importación y cuadros se define en SEIS-CUADROS.md.'];
for(const e of epics){md.push(`\n## ${e} — ${data.find(r=>r.epic===e).epic_name}`);for(const r of data.filter(r=>r.epic===e))md.push(`\n### ${r.id} · ${r.title}\n\n**Prioridad:** ${r.priority} · **Entrega:** ${r.release} · **Estado:** ${r.status}\n\n**Historia:** ${r.story}\n\n**Reglas:** ${r.rules.join(' ')}\n\n**Datos:** ${r.fields.join(', ')}.\n\n**Dependencias:** ${r.dependencies.join(', ')||'Ninguna'}.\n\n**Criterios de aceptación:**\n\n${r.acceptance.map((c,i)=>`${i+1}. ${c}`).join('\n')}\n\n**Subtareas:**\n\n${r.tasks.map(t=>'- [ ] '+t).join('\n')}\n\n**Pruebas especificadas:**\n\n${r.tests.map(t=>`- **${t.id}:** ${t.scenario}. Resultado esperado: ${t.expected}`).join('\n')}\n\n**Valida:** ${r.validation_owner}.\n\n**Terminado:** ${r.definition_of_done}\n\n**Estimación:** ${r.estimate}.`);}
await writeFile(new URL('docs/BACKLOG.md',root),md.join('\n'));
const columns=['id','epic','epic_name','priority','release','title','actor','story','rules','acceptance','fields','dependencies','tasks','tests','validation_owner','status','estimate','definition_of_done'];
const serialize=x=>Array.isArray(x)?x.map(v=>typeof v==='object'?JSON.stringify(v):v).join('\n'):x;
const csv='\uFEFF'+[columns,...data.map(r=>columns.map(c=>serialize(r[c])))].map(row=>row.map(csvCell).join(',')).join('\r\n');
await writeFile(new URL('data/backlog.csv',root),csv);
console.log(`${data.length} historias, ${epics.length} épicas; ${criteria} criterios y ${tests} pruebas especificadas.`);
