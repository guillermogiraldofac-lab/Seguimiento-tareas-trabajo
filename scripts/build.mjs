import {readFile,writeFile,mkdir} from 'node:fs/promises';
const root=new URL('../',import.meta.url);
const get=p=>readFile(new URL(p,root),'utf8');
const [html,css,domain,content,app]=await Promise.all(['src/template.html','src/styles.css','src/domain.mjs','src/content.js','src/app.mjs'].map(get));
const js=[domain.replace(/^export /gm,''),content,app.replace(/^import .*?;\s*$/gm,'')].join('\n');
if(/<\/script/i.test(js))throw Error('Contenido de script no seguro para incrustar.');
const result=html.replace('/* STYLES */',()=>css).replace('/* SCRIPT */',()=>js);
await writeFile(new URL('index.html',root),result);
console.log(`HTML autónomo creado: ${Buffer.byteLength(result)} bytes`);
