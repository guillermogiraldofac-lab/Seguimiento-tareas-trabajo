import {readdir,readFile,writeFile} from 'node:fs/promises';
const root=new URL('../',import.meta.url);
const docs={};
for(const name of (await readdir(new URL('docs/',root))).filter(x=>x.endsWith('.md')).sort())docs[name]=await readFile(new URL('docs/'+name,root),'utf8');
const backlog=JSON.parse(await readFile(new URL('data/backlog.json',root),'utf8'));
const templates=JSON.parse(await readFile(new URL('data/plantillas-areas.json',root),'utf8'));
const encode=v=>JSON.stringify(v).replaceAll('<','\\u003c');
await writeFile(new URL('src/content.js',root),`const BACKLOG = ${encode(backlog)};\nconst TEMPLATES = ${encode(templates)};\nconst DOCUMENTS = ${encode(docs)};\n`);
console.log(`${backlog.length} requisitos y ${Object.keys(docs).length} documentos sincronizados.`);
