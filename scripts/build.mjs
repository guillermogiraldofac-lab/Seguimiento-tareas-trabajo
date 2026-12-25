import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {resolve,relative,dirname,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=new URL('../',import.meta.url);
const get=p=>readFile(new URL(p,root),'utf8');
const [html,css,domain,tracking,monitor,content,app]=await Promise.all(['src/template.html','src/styles.css','src/domain.mjs','src/tracking.mjs','src/monitor.mjs','src/content.js','src/app.mjs'].map(get));
const monitorCSS=await get('src/monitor.css');
const officeDomain=await get('src/office-domain.mjs'),officeUI=await get('src/office.mjs'),officeCSS=await get('src/office.css'),gabyUI=await get('src/gaby.mjs');
const args=process.argv.slice(2);
const dataIndex=args.indexOf('--local-data'),outputIndex=args.indexOf('--output');
let initial=null;
let destination=fileURLToPath(new URL('index.html',root));
if(dataIndex!==-1){
  if(!args[dataIndex+1]||outputIndex===-1||!args[outputIndex+1])throw Error('Datos locales requieren --output fuera del proyecto público.');
  destination=resolve(args[outputIndex+1]);
  const rel=relative(fileURLToPath(root),destination);
  if(rel!=='..'&&!rel.startsWith('..'+sep))throw Error('No se pueden incorporar datos locales dentro del proyecto público.');
  initial=JSON.parse(await readFile(resolve(args[dataIndex+1]),'utf8'));
  if(initial.schema!==2||!Array.isArray(initial.tasks))throw Error('Archivo de datos locales inválido.');
}
const embedded='const INITIAL_DATA = '+JSON.stringify(initial).replaceAll('<','\\u003c')+';';
const clean=s=>s.replace(/^import .*?;\s*$/gm,'').replace(/^export /gm,'');
const js=[clean(domain),clean(tracking),clean(officeDomain),content,embedded,clean(monitor),clean(officeUI),clean(gabyUI),clean(app)].join('\n');
if(/<\/script/i.test(js))throw Error('Contenido de script no seguro para incrustar.');
const result=html.replace('/* STYLES */',()=>css+'\n'+monitorCSS+'\n'+officeCSS).replace('/* SCRIPT */',()=>js);
await mkdir(dirname(destination),{recursive:true});
await writeFile(destination,result);
console.log(`HTML ${initial?'local con datos del usuario':'público con ejemplos'} creado: ${Buffer.byteLength(result)} bytes`);
