import routes from './routes.json'
import {mapping,regions} from './muscles.json'
import fascia from './fascia.json'
import {BufferGeometry,BufferAttribute} from 'three'

const $=s=>document.querySelector(s)
const extra=Object.entries(fascia).map(([name,[p,t]])=>{
 const v=Float32Array.from(p,x=>x/1000),f=Uint32Array.from(t)
 const g=new BufferGeometry()
 g.setAttribute('position',new BufferAttribute(v,3));g.setIndex(new BufferAttribute(f,1));g.computeVertexNormals()
 return {name,v,f,n:g.attributes.normal.array,count:v.length/3,id:2,rgb:[237,219,185]}
})
const list=routes.map(([id,name,group,color,info,text,angle,path,note])=>({id,name,group,color,info,parts:text.split(' '),angle,path,note,tab:group==='功能吊帶'?1:2}))
Object.entries(regions).forEach(([name,parts],i)=>list.push({id:['TR','HN','LLM','UL'][i],name,parts,tab:0,group:'解剖分區',color:['#67e3dc','#ff9771','#99bbff','#e4a0f8'][i],angle:0,info:'按圖譜部位分組，其他結構包含肌腱、滑囊與筋膜等。'}))
for(const [id,name,parts,color] of [
 ['SUP','淺層示例','胸大肌 斜方肌 闊背肌 三角肌 腹外斜肌 臀大肌 腓腸肌','#ff9682'],
 ['DEEP','深層示例','多裂肌 腹橫肌 腰大肌 腰方肌 脛後肌 閉孔內肌 頸長肌','#60e4cd']
])list.push({id,name,parts:parts.split(' '),color,info:'代表性肌肉，深淺關係依部位與觀察方向而異。',group:'深淺層示例',tab:0,angle:3.14})
let tags=false
const clean=k=>k.replace(/^-/,'')
const sides={l:'左',r:'右'}
const sideOf=name=>name==='Iliocostalis colli muscle'?'l':name.match(/\.([lr])$/)?.[1]
const root=name=>name.replace(/\.[lr]$/,'')
const aliases={髂脛束:['髂脛束','髂脛帶','ITB'],脛前肌:['脛前肌','脛骨前肌'],脛後肌:['脛後肌','脛骨後肌'],足底筋膜:['足底筋膜','足底腱膜'],闊背肌:['闊背肌','背闊肌'],豎脊肌:['豎脊肌','豎脊筋','豎脊肌群'],菱形肌:['菱形肌','大菱形肌','小菱形肌'],腓腸肌:['腓腸肌','腓腸筋'],半腱肌:['半腱肌','半腱肌腱'],屈指肌群:['屈指肌','指淺屈肌','指深屈肌'],髂肌:['髂肌','髂腰肌'],腰大肌:['腰大肌','髂腰肌'],腕伸肌群:['腕伸肌','伸腕肌'],伸指肌群:['伸指肌','指伸肌'],跟腱:['跟腱','阿基里斯腱']}
const matches=(p,k)=>(aliases[k]||[k]).some(v=>Object.values(p.rows).some(t=>t.includes(v)))
const counts={}
const find=id=>list.find(r=>r.id===id)
const rgb=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16))
let tab=2,chosen=[],side='',mode='mark',op='union',fade=11,disabled=new Set(),solo='',play=false,nodes=true,arrows=true
let data,api,enabled=false,cache=new WeakMap(),showPanel=false
export const active=()=>enabled&&chosen.length>0
const sign=(r,k)=>!side?'':k.startsWith('-')?(side==='l'?'r':'l'):side
const belongs=(m,r,k)=>mapping[clean(k)].includes(root(m.name))&&(!side||!sideOf(m.name)||sideOf(m.name)===sign(r,k))
const pool=d=>[...d[2],...extra,...d[1].filter(m=>m.name.startsWith('Sacrotuberous ligament'))]
function build(d){
 if(cache.has(d))return cache.get(d)
 const rows=d.slice(),focus=[],other=[],ids=new Set()
 for(const m of pool(d)){
  const hits=chosen.filter(r=>r.parts.some(k=>!disabled.has(clean(k))&&belongs(m,r,k)&&(!solo||clean(k)===solo)))
  if(hits.length&&(solo||op==='union'||(op==='and'?hits.length===chosen.length:hits.length===1))){
   ids.add(m.name)
   focus.push({...m,rgb:rgb(hits.length>1?'#fff9de':hits[0].color)})
  }else if(m.id===2&&!extra.includes(m))other.push(m)
 }
 rows[1]=d[1].filter(m=>!ids.has(m.name))
 rows[2]=other;rows[12]=focus
 cache.set(d,rows)
 return rows
}
export function filterLayers(d,options){
 if(!active())return [d,options]
 const rows=build(d),o=options.filter(([id])=>id!==2&&rows[id]?.length)
 const a=options.find(([id])=>id===2)?.[1]??1
 if(mode!=='only'&&fade&&rows[2].length)o.push([2,fade/100])
 if(rows[12].length)o.push([12,a])
 const count=$('#routeCount')
 if(count)count.textContent=rows[12].length?'符合 '+rows[12].length+' 個模型物件':'無符合物件，請調整比較或勾選'
 return [rows,o]
}
function refresh(rebuild=true){
 cache=new WeakMap()
 if(rebuild)render()
 api.apply()
}
function camera(r){
 if(r)api.model.view(side==='r'?-r.angle:r.angle)
}
function choose(id,replace=false){
 const r=find(id)
 if(replace)chosen=[]
 chosen=chosen.includes(r)?chosen.filter(c=>c!==r):[...chosen,r]
 solo='';disabled.clear()
 if(chosen.length<2)op='union'
 if(chosen.length===1)camera(chosen[0])
 if(!chosen.length)mode='mark'
 refresh()
}
function focus(k){
 if(!data||!mapping[k].length)return
 solo=solo===k?'':k
 disabled.delete(k)
 refresh()
 if(!solo){camera(chosen[0]);return}
 const r=chosen.find(r=>r.parts.some(t=>clean(t)===k))
 const key=r.parts.find(t=>clean(t)===k)
 const mesh=pool(data).filter(m=>belongs(m,r,key))
 const lo=[Infinity,Infinity,Infinity],hi=lo.map(x=>-x)
 for(const m of mesh)for(let i=0;i<m.v.length;i++){
  lo[i%3]=Math.min(lo[i%3],m.v[i]);hi[i%3]=Math.max(hi[i%3],m.v[i])
 }
 if(!mesh.length)return
 const p=lo.map((x,i)=>(x+hi[i])/2)
 const angle=Math.abs(p[0])>13?Math.sign(p[0])*.9+(p[2]<-2?Math.sign(p[0])*1.3:0):p[2]<-1?Math.PI:0
 const foot=p[1]<7
 const back=/膕|腓腸|跟腱|半腱|半膜|股二頭|闊背|斜方|豎脊|多裂|臀大|菱形|胸腰|棘下|薦結節/.test(k)
 api.model.view(foot?0:back?Math.PI:angle,Math.max(1,Math.min(14,110/Math.max(...hi.map((x,i)=>x-lo[i])))),p,foot?(/足底|趾短屈/.test(k)?-1.5:1.5):0,true)
 if(narrow())fold()
}
const narrow=()=>matchMedia('(max-width:1100px)').matches
function fold(){
 showPanel=false;render()
}
const button=(action,text,on=false)=>'<button data-cmd="'+action+'" aria-pressed="'+on+'">'+text+'</button>'
function render(){
 const pane=$('#chainPane')
 pane.hidden=!enabled||!showPanel
 $('#chains').hidden=!enabled
 $('#routeOpen').hidden=!enabled||showPanel
 $('#routeOpen').textContent=chosen.length?chosen.map(r=>r.id).join(' · ')+' ▾':'肌肉分類 ▾'
 document.querySelector('main').classList.toggle('routesOpen',!pane.hidden)
 $('#chains').innerHTML='<div class="chainTitle">肌肉分類</div><div class="chainTabs">'+button('clear','全部肌肉',!chosen.length)+['解剖分區','功能吊帶','筋膜經線'].map((v,i)=>button('tab'+i,v,i===tab&&showPanel)).join('')+'</div>'
 if(pane.hidden)return
 const closed=new Set([...pane.querySelectorAll('details:not([open]) summary')].map(s=>s.textContent))
 const scroll=pane.scrollTop,items=list.filter(r=>r.tab===tab)
 let html='<div class="chainHead"><strong>'+['解剖分區','功能吊帶','筋膜經線'][tab]+'</strong>'+button('fold','收合 ×')+'</div>'
 html+='<p>'+(tab===2?'依提供的 12 條路徑 · 可跨分類複選':'暫定分類 · '+(tab?'常見吊帶教學示例':'按圖譜區域整理'))+'</p>'
 for(const g of new Set(items.map(r=>r.group))){
  html+='<details '+(closed.has(g)?'':'open')+'><summary>'+g+'</summary><div class="pickGrid">'+items.filter(r=>r.group===g).map(r=>'<button data-pick="'+r.id+'" style="--tag:'+r.color+'" aria-pressed="'+chosen.includes(r)+'"><b>'+r.id+'</b>'+r.name+'</button>').join('')+'</div></details>'
 }
 if(chosen.length){
  const keys=[...new Set(chosen.flatMap(r=>r.parts.map(clean)))]
  html+='<div class="picked">'+chosen.map(r=>'<button data-pick="'+r.id+'" style="color:'+r.color+'">'+r.id+' ×</button>').join('')+button('clear','清除')+'</div>'
  html+='<div class="lineOpts">'+button('both','雙側',!side)+button('l','左側起',side==='l')+button('r','右側起',side==='r')+'</div>'
  html+='<div class="lineOpts">'+button('mark','強調',mode==='mark')+button('only','獨立',mode==='only')+button('path','路徑',mode==='path')+'</div>'
  if(chosen.length>1)html+='<div class="lineOpts">'+button('union','聯集',op==='union')+button('and','交集',op==='and')+button('xor','各自獨有',op==='xor')+'</div><p>米白代表重疊物件。交集只保留全數共有者。</p>'
  html+='<div class="lineOpts">'+button('prev','上一段')+button('tags','名稱',tags)+button('next','下一段')+'</div>'
  if(solo)html+='<p>聚焦中 · '+solo+' ｜ 點「全線視角」恢復</p>'
  if(mode!=='only')html+='<label class="fade">其他肌肉<input type="range" min="0" max="60" id="fade" value="'+fade+'"><output>'+fade+'%</output></label>'
  if(mode==='path')html+='<div class="lineOpts">'+button('play',play?'暫停':'播放',play)+button('arrows','箭頭',arrows)+button('nodes','節點',nodes)+'</div><p>示意線依原分類繪製，不隨物件篩選改變。箭頭僅表示閱讀順序。解剖分區無路徑。</p>'
  html+='<p id="routeCount"></p>'
  for(const r of chosen)html+='<section class="routeInfo"><strong style="color:'+r.color+'">'+r.id+' · '+r.name+'</strong><p>'+r.info+(r.note||'')+'</p>'+(r.path?'<p>'+r.parts.map(k=>(side?sides[sign(r,k)]:k.startsWith('-')?'對側':'')+clean(k)).join(' → ')+'</p>':'')+'</section>'
  html+='<div class="picked">'+button('all','全部勾選')+button('none','全部取消')+button('reset','全線視角')+'</div><p>點名稱聚焦單一組織，再點恢復。右側數字為清單提及的方位數。</p>'
  html+=keys.map(k=>{
   const count=counts[k]??=api.all.filter(p=>matches(p,k)).length
   return '<div class="partRow"><input aria-label="'+k+'" type="checkbox" data-key="'+k+'" '+(disabled.has(k)?'':'checked')+(mapping[k].length?'':' disabled')+'><button data-zoom="'+k+'" aria-pressed="'+(solo===k)+'" '+(mapping[k].length?'':'disabled')+'>'+k+(mapping[k].length?'':' · 僅示意')+'</button><button data-links="'+k+'" '+(count?'':'disabled')+'>'+count+' ›</button></div>'
  }).join('')
 }
 html+='<p>肌筋膜連結屬理論模型。清單文字相符不代表疼痛來源，部分肌束與肌群以整肌或代表結構顯示。</p>'
 pane.innerHTML=html;pane.scrollTop=scroll
 const cnt=$('#routeCount')
 if(cnt&&data)cnt.textContent='符合 '+build(data)[12].length+' 個模型物件'
}
function handle(e){
 const b=e.target.closest('button')
 if(!b)return
 const {pick,cmd,zoom,links}=b.dataset
 if(pick)return choose(pick)
 if(zoom)return focus(zoom)
 if(links)return api.related(links,api.all.filter(p=>matches(p,links)))
 if(!cmd)return
 if(cmd==='tags'){tags=!tags;refresh();return}
 if(cmd==='next'||cmd==='prev'){
  const steps=[...new Set(chosen.flatMap(r=>r.parts.map(clean)))].filter(k=>mapping[k].length&&!disabled.has(k))
  if(steps.length){
   const i=solo?steps.indexOf(solo):cmd==='next'?-1:0
   focus(steps[(i+(cmd==='next'?1:-1)+steps.length)%steps.length])
  }
  return
 }
 if(cmd==='fold')return fold()
 if(cmd==='open'||cmd.startsWith('tab')){
  if(cmd!=='open')tab=+cmd.slice(-1)
  showPanel=true
  if(narrow())api.closeMenu()
  render();$('#chainPane').scrollTop=0;return
 }
 solo=''
 if(cmd==='clear'){tags=false;chosen=[];op='union';disabled.clear();mode='mark';side='';play=false;showPanel=false}
 if(['l','r','both'].includes(cmd)){side=cmd==='both'?'':cmd;camera(chosen[0])}
 if(['only','mark','path'].includes(cmd))mode=cmd
 if(['union','and','xor'].includes(cmd))op=cmd
 if(cmd==='nodes')nodes=!nodes
 if(cmd==='arrows')arrows=!arrows
 if(cmd==='play')play=!play
 if(cmd==='all')disabled.clear()
 if(cmd==='none')disabled=new Set(chosen.flatMap(r=>r.parts.map(clean)))
 if(cmd==='reset')camera(chosen[0])
 refresh()
}
export function routeLinks(p){
 const keys=Object.keys(mapping).filter(k=>matches(p,k))
 const hits=list.filter(r=>r.tab===2&&r.parts.some(k=>keys.includes(clean(k))))
 return hits.length?'<h3>清單提及的組織與筋膜經線</h3><p class="note">'+keys.join('、')+' · 依名稱比對，僅供延伸觀察</p><div class="tags">'+hits.map(r=>'<button data-route="'+r.id+'">'+r.id+' '+r.name+'</button>').join('')+'</div>':''
}
export function setupChains(callbacks){
 api=callbacks
 $('#tuning').insertAdjacentHTML('beforebegin','<div id="chains" hidden></div>')
 $('main').insertAdjacentHTML('beforeend','<section class="glass" id="chainPane" hidden></section><button id="routeOpen" class="glass" data-cmd="open" hidden></button>')
 $('#stage').insertAdjacentHTML('beforeend','<svg id="routePaths" aria-hidden="true"></svg>')
 for(const sel of ['#chains','#chainPane','#routeOpen'])$(sel).onclick=handle
 $('#chainPane').onchange=e=>{
  const k=e.target.dataset.key
  if(!k)return
  solo='';if(disabled.has(k))disabled.delete(k);else disabled.add(k)
  refresh()
 }
 $('#chainPane').oninput=e=>{if(e.target.id==='fade'){fade=+e.target.value;e.target.nextElementSibling.value=fade+'%';api.apply()}}
 document.addEventListener('click',async e=>{
  const b=e.target.closest('[data-route]')
  if(!b)return
  $('dialog').close()
  await api.muscle()
  tab=2;side='';showPanel=!narrow();mode='mark'
  choose(b.dataset.route,true)
 })
}
export function setChains(on,modelData){
 data=modelData
 if(enabled===on)return
 enabled=on
 if(!on){tags=false;chosen=[];solo='';showPanel=false;disabled.clear();op='union';mode='mark';side=''}
 render()
}
function namesSVG(project){
 if(!tags||!data)return ''
 const parts=build(data)[12],out=[],last=[-100,-100]
 const w=$('#stage').clientWidth,h=$('#stage').clientHeight
 const keys=[...new Set(chosen.flatMap(r=>r.parts.map(clean)))]
 const points=[]
 for(const k of keys){
  const m=parts.find(m=>mapping[k].includes(root(m.name)))
  if(!m)continue
  if(!m.mid){
   const p=[0,0,0]
   for(let i=0;i<m.v.length;i++)p[i%3]+=m.v[i]/m.count
   m.mid=p
  }
  const [x,y]=project(m.mid)
  if(x>0&&x<w&&y>0&&y<h)points.push({x,y,k})
 }
 for(const {x,y,k} of points.sort((a,b)=>a.y-b.y)){
  const i=last[0]<last[1]?0:1
  const ty=Math.max(18,y,last[i]+20)
  if(ty>h-5||ty-y>60)continue
  const pad=Math.min(145,Math.max(10,w*.5-175))
  const tx=i?w-pad:pad
  last[i]=ty
  out.push('<path stroke="#9ddfd9" stroke-width=".9" fill="none" d="M'+x+' '+y+' L'+(i?tx-k.length*13-3:tx+k.length*13+3)+' '+ty+'"/><circle cx="'+x+'" cy="'+y+'" r="2.5" fill="#77ffde"/><text text-anchor="'+(i?'end':'start')+'" x="'+tx+'" y="'+(ty+4)+'">'+k+'</text>')
 }
 return out.join('')
}
export function paths(project){
 const svg=$('#routePaths')
 if(!svg)return
 if(!active()){svg.replaceChildren();return}
 if(mode!=='path'){svg.innerHTML=namesSVG(project);return}
 svg.innerHTML=chosen.filter(r=>r.path).map(r=>(side?[side]:['l','r']).map(s=>{
  const points=r.path.map(([x,y,z])=>project([x*(s==='l'?1:-1)*180/171.05,y*180/171.05,z*180/171.05]))
  const id='tip'+r.id+s
  return '<marker id="'+id+'" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto"><path d="M0 0 L5 3 L0 6Z" fill="'+r.color+'"/></marker><polyline fill="none" stroke="'+r.color+'" stroke-width="2.3" points="'+points.join(' ')+'" '+(arrows?'marker-mid="url(#'+id+')" marker-end="url(#'+id+')"':'')+'/>'+(nodes?points.map(([x,y])=>'<circle cx="'+x+'" cy="'+y+'" r="3.2" fill="'+r.color+'" stroke="#132030"/>').join(''):'')+'<polyline class="flow" points="'+points.join(' ')+'" style="animation-play-state:'+(play?'running':'paused')+'"/>'
 }).join('')).join('')+namesSVG(project)
}
