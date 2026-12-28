import {build} from 'esbuild'
import {readFileSync,existsSync} from 'node:fs'
const read=f=>readFileSync(f,'utf8')
const pages=JSON.parse(read('pages.json'))
for(const [id,p] of Object.entries(pages)){
 if(id!==p.id || !p.title || p.rel.some(k=>!pages[k]) || !existsSync(''+p.file+'.pdf') || !Number.isInteger(p.page) || p.page<2 || Object.values(p.rows).reduce((a,v)=>a+v.split('·').length,0)!==p.n) throw Error(id)
}
await build({entryPoints:['main.js'],bundle:true,minify:true,outfile:'app.js',
 banner:{js:`fetch('./pages.json',{cache:'no-cache'}).then(r=>r.json()).then(data=>{window.atlasPages=data;`},
 footer:{js:`}).catch(()=>{document.querySelector('main').textContent='無法載入方位資料，請重新整理。'})\n/* ${read('node_modules/lucide/LICENSE')}
${read('node_modules/three/LICENSE')} */`}})
console.log('Verified',Object.keys(pages).length,'locations')
