import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {loadLayers} from './layers'
import {cn} from './validation'
import {mapping} from './muscles.json'
import db from './registry.json'
import v8 from './candidate8.json'
import v11 from './candidate11.json'
import v12 from './candidate12.json'
import v122 from './patch13.json'
import fascia from './fascia.json'

const status='專業複核 幾何校正 尚待確認 疑似錯位 確認錯誤 缺失待核'.split(' '),colors=['#64de9c','#69b3ff','#f5d776','#ff9953','#ff697c','#edf2ff']
const objects=db.objects,esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const dot=k=>'<i class="dot13" style="background:'+colors[k]+'"></i>'
const tag=k=>dot(k)+status[k]
const groups='J J C C C CS S S SE E EW WP D T T L L LH H H K K A FZ'.split(' ')
const defaults={J:2,C:5,S:8,T:14,E:10,W:12,P:12,D:13,L:17,H:19,K:21,A:23,F:24,Z:24}
const questions=[
'對照視野、視力或顱神經檢查，必要時以顱底影像確認。','比對張口軌跡、疼痛與關節聲，關節盤位置需另以適當影像判讀。','核對上頸活動與枕部感覺分布，勿由模型推斷血管安全性。','比對肌節、皮節與反射，神經根與椎間孔可由 MRI 複核。','比較頸部動作與症狀，血管及軟組織位置可用超音波對照。','比較上肢感覺、肌力與姿勢相關變化，血管疑慮需臨床血流評估。','觀察肩胛活動並比較外旋、外展肌力。','對照主被動活動與肌力，必要時檢視肩袖超音波或 MRI。','檢視上臂肌力與感覺，必要時以神經傳導檢查定位。','比較屈肘前後感覺及肌力，動態超音波可觀察尺神經。','比較旋前、指屈及拇指對掌，區分近端與腕部病灶。','核對手指感覺、魚際肌力與誘發症狀，必要時對照超音波或神經傳導。','比較各指獨立屈伸、感覺及血流。','對照呼吸與胸椎活動，先排除急性胸腔問題。','胸痛或喘需先評估心肺急症，靜態圖譜無法判斷病因。','腹部症狀需依病史與腹部檢查判斷，必要時以影像確認。','比對下肢肌節、皮節與反射，必要時由腰椎影像確認。','核對會陰感覺、骨盆底功能與排泄史。新發尿滯留或鞍區麻木需緊急評估。','比較髖活動、肌力與腰椎神經學表現，深臀變異需影像確認。','比較伸膝、內收與大腿感覺，核對血流。','核對膝活動、穩定性、足部脈搏及腓骨頭附近感覺。','比較足背屈、外翻與足底屈，急劇腫痛或無力需及時評估。','對照足底感覺及踝部肌腱滑動，必要時用超音波核對。','比較足趾動作、足底感覺與負重疼痛部位。']
const routes=[
['正中神經',[1401,1387,1393,1397,1389,1394,1398,'外側束','內側束','外側根','內側根','正中神經近段','正中神經遠段',1474,1467]],
['腋神經',[1401,1387,1393,1397,1388,1395,'下幹後股',1413,1412]],['尺神經',[1401,1397,1398,'內側束','尺神經',1455,1454,1451]],
['坐骨神經',[1537,1538,1543,1497,1496,'腓腸神經']],['脛神經',[1537,1538,1541]],
['舌咽神經',['舌咽神經','頸動脈竇支',2140,2074]],['臂神經叢',[1401,1387,1393,1397,1388,1395,'下幹後股',1413,'外側束','內側束',2240]]]
let popup,open,meta
export function setup13(terms,all,detail){
 const byName=new Map(),aliases={}
 for(const [k,names] of Object.entries(mapping))for(const n of names)if(!aliases[n]||aliases[n].length>k.length)aliases[n]=k
 for(const o of objects){
  const key=o.name.replace(/\.[lr]$|^(Left|Right) /g,'')
  o.cn=o.alias||terms[key]||cn[key]||aliases[key]||''
  o.label=(o.id>=db.base?'':o.side)+(o.cn||key)
  o.search=[o.id,o.name,o.label,o.cn,terms[key],cn[key],aliases[key],o.name.includes('brachial plexus')?'臂神經叢':''].join(' ').toLowerCase()
  o.flags=[];o.rels=[];o.events=[];byName.set(o.name,o.id)
 }
 for(const [i,t,m] of db.issues)objects[i].flags.push([t,m])
 for(const [i,j,t,src] of db.relations){
  objects[i].rels.push([j,t,src])
  if(!['名稱配對','分區工作表','V12 觀測'].includes(src))objects[j].rels.push([i,t,src])
 }
 for(const [v,i,j,t,src] of db.events){
  objects[i].events.push([v,j,t,src])
  if(j!=null)objects[j].events.push([v,i,t,src])
 }
 const counterparts=objects.map(o=>o.rels.find(r=>r[2]==='名稱配對')?.[0]??o.id)
 function regionPage(p){return p.id[0]==='K'&&Number(p.id.slice(1))>=24?22:defaults[p.id[0]]||1}
 function fromPage(p){
  const r=regionPage(p),text=Object.values(p.rows).join(' ')
  const linked=objects.filter(o=>o.id<db.base&&o.cn.length>=2&&text.includes(o.cn)&&o.side!=='左'&&o.regions.includes(r)).sort((a,b)=>Number(b.regions.includes(r))-Number(a.regions.includes(r))||b.cn.length-a.cn.length)
  return [linked[0]?.id??db.frames[r-1][0][0],r,linked]
 }
 function launch(i=1400,page){
  if(!popup)build()
  popup.showModal();open(i,page)
 }
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-v13],[data-hyp13]')
  if(!b)return
  const p=all.find(x=>x.id===b.dataset.hyp13)
  launch(p?fromPage(p)[0]:Number(b.dataset.v13),p)
 })
 function build(){
 popup=document.createElement('dialog');popup.id='atlas13';document.body.append(popup)
 const options=(a,start=0)=>a.map((x,i)=>'<option value="'+(i+start)+'">'+esc(x)+'</option>').join('')
 popup.innerHTML=`<div class="head13"><strong>解剖驗收 <small>V13.0</small></strong><span>全身 24 區 · 教學用途</span><button id="exit13">返回 ×</button></div>
 <div class="grid13"><div class="left13"><input id="find13" placeholder="搜尋組織、英文或 ID" aria-label="搜尋組織">
 <select id="region13" aria-label="區域"><option value="0">全部 24 區</option>${options(db.regions.map((n,i)=>String(i+1).padStart(2,0)+'　'+n),1)}</select>
 <div class="tw13"><select id="sys13" aria-label="系統"><option value="">全部系統</option>${options(db.systems)}</select><select id="side13" aria-label="側別"><option value="">所有側別</option><option>左</option><option>右</option></select></div>
 <select id="flag13" aria-label="問題分類"><option value="">所有問題分類</option>${['缺失待核','疑似重複','疑似錯位','斷裂待判','推估重建'].map(x=>'<option>'+x+'</option>').join('')}</select>
 <div id="states13"></div><div class="tw13"><small id="count13"></small><button id="clear13">清除篩選</button></div><div id="list13"></div></div>
 <div class="mid13"><div id="view13"></div><div class="tool13"><button id="whole13">全身</button><button id="zoom13">聚焦</button><button id="isolate13">單獨</button><button id="rel13">相關</button><button id="trace13">路徑</button></div>
 <div class="cap13"><span id="msg13">讀取模型中…</span><br><label><input type="checkbox" id="bones13" checked> 骨骼參照</label>　<label><input type="checkbox" id="tone13"> 依驗收狀態著色</label></div></div>
 <div id="right13"></div></div>`
 const $=s=>popup.querySelector('#'+s+'13'),fields=['find','region','sys','side','flag']
 let current=1400,region=6,page=null,statusFilter=-1,limit=60,shown=[],drafts={},picked=[],mode='rel',ready=false
 const storage='clinicalAtlas.V13.local.1'
 try{drafts=JSON.parse(localStorage.getItem(storage)||'{}')}catch{}
 const state=o=>drafts[o.id]?.status??o.status
 const button=i=>'<button data-id13="'+i+'" class="'+(i===current?'selected13':'')+'">'+dot(state(objects[i]))+'<span>'+esc(objects[i].label)+'</span><small>#'+i+'</small></button>'
 function list(){
  const query=$('find').value.toLowerCase().trim()
  let a=objects.filter(o=>(!query||o.search.includes(query)||(o.regions.some(r=>db.regions[r-1].includes(query))))&&(+$('region').value===0||o.regions.includes(+$('region').value))&&(!$('side').value||o.side===$('side').value)&&($('sys').value===''||o.sys===+$('sys').value)&&(!$('flag').value||o.flags.some(q=>q[0]===$('flag').value)))
  $('states').innerHTML=status.map((x,i)=>'<button class="'+(statusFilter===i?'selected13':'')+'" data-status13="'+i+'">'+tag(i)+' <small>'+a.filter(o=>state(o)===i).length+'</small></button>').join('')
  if(statusFilter>=0)a=a.filter(o=>state(o)===statusFilter)
  if(query)a.sort((a,b)=>Number(b.id===Number(query))-Number(a.id===Number(query))||Number(b.cn===query)-Number(a.cn===query))
  $('count').textContent=a.length+' 筆紀錄'
  $('list').innerHTML=a.slice(0,limit).map(o=>button(o.id)).join('')+(limit<a.length?'<button id="more13">顯示更多</button>':'')
 }
 function reset(){fields.forEach(k=>$(k).value=k==='region'?'0':'');limit=60;statusFilter=-1;list()}
 function path(o){
  const sd=o.side||'右'
  const match=routes.find(([name,ids])=>o.search.includes(name)||o.cn===name)||routes.find(([,ids])=>ids.some(j=>typeof j==='string'?o.name===sd+j:j===o.id||counterparts[j]===o.id))
  return match?match[1].map(j=>typeof j==='string'?db.variants[sd+j]:sd==='右'?counterparts[j]:j):[]
 }
 function link(i){return '<button data-pair13="'+i+'">同看</button>'}
 function info(){
  const o=objects[current],r=region-1,sd=o.side==='左'?1:0,related=all.filter(p=>o.cn.length>=2&&Object.values(p.rows).join('').includes(o.cn))
  const route=path(o),ctx=db.frames[r][sd]
  const refs=o.rels.filter(x=>!['V12 觀測','分區工作表','名稱配對'].includes(x[2]))
  const hypothesis=page?fromPage(page)[2]:[]
  picked=[...new Set([...hypothesis.filter(x=>x.regions.includes(region)).slice(0,4).map(x=>o.side==='左'?counterparts[x.id]:x.id),...ctx,...refs.filter(x=>x[2]==='典型解剖 · 待複核').map(x=>x[0])])]
  $('isolate').disabled=!o.verts
  $('trace').disabled=!route.length
  const cards=arr=>arr.map(i=>'<div class="duo13">'+button(i)+link(i)+'</div>').join('')
  const notes=drafts[current]
  $('right').innerHTML=`<small>${db.systems[o.sys]} · #${current} · ${o.method}</small><h2>${esc(o.label)}</h2><small>${esc(o.name)}</small>
  <div class="status13">${tag(state(o))} ${notes?'· 本機草稿':''}</div>
  <small>${o.verts?o.verts+' 點 · '+o.faces+' 面 · '+o.pieces+' 連通片':'無獨立網格'} · ${current<db.base?'原始高細節統計':o.verts?'V12.2 分段':'查缺'}</small>
  ${o.flags.map(([t,m])=>'<p class="warn13">'+t+' · '+esc(m)+'</p>').join('')}
  <div class="tw13">${o.regions.map(x=>'<button data-area13="'+x+'">'+db.regions[x-1]+'</button>').join('')}</div>
  ${page?'<h3>臨床假設 · '+esc(page.title)+'</h3><small>'+(hypothesis.length?'同區文字命中，請選擇要觀察的結構':'無同區文字命中，先顯示區域參照')+'</small>'+cards(hypothesis.slice(0,8).map(x=>x.id)):''}
  <h3>區域依據 · ${db.regions[r]}</h3><p>${db.prompts[r]}</p><small>區域參照，非每個結構的直接關係</small>
  <h3>仍需確認</h3><p>${esc(o.task)}</p><p>${questions[r]}</p>
  <details open><summary>指定關係 · ${refs.length}</summary>${refs.map(([j,t,src])=>'<small>'+esc(t)+' · '+src+'</small>'+cards([j])).join('')||'<p>尚無專屬規則，先核對區域與側別。</p>'}</details>
  <details><summary>定位參照與路徑</summary>${cards(picked)}${route.length?'<p>相關節點，包含分支或伴行物件，未證實全程連通</p>'+cards(route):''}</details>
  <details><summary>V12 相交候選 · ${o.near?.length??'—'}</summary><p>相交可能是穿插。局部試版未沿用全身相交資料。</p>${cards(o.near||[])}</details>
  <details><summary>校正歷程 · ${o.events.length}</summary>${o.events.slice().reverse().map(([v,j,t,f])=>'<p>V'+v+' · '+esc(t)+'</p><small>'+f+'</small>'+(j!=null?cards([j]):'')).join('')||'<p>未連結個別歷程。</p>'}</details>
  <details><summary>臨床假設 · ${related.length?'文字命中':'同區方位'}</summary>${(related.length?related:all.filter(p=>groups[r].includes(p.id[0]))).map(p=>'<button data-go13="'+p.id+'">'+p.id+' '+esc(p.title)+'</button>').join('')||'原始資料無此區方位。'}</details>
  <details><summary>管理紀錄 · 本機</summary><p>僅儲存在此瀏覽器，不改公開驗收。請勿輸入病患資料。</p><select id="grade13" aria-label="草稿狀態">${options(status)}</select><textarea id="note13" placeholder="關係、證據來源、複核人及限制">${esc(notes?.note||'')}</textarea><div class="tw13"><button id="save13">存草稿</button><button id="undo13">還原此筆</button><button id="export13">匯出全部草稿</button></div><small id="feedback13"></small></details>
  <p>版本標記限指定關係。靜態圖譜不能確診壓迫或替代檢查。</p>`
  $('grade').value=state(o)
  function update(del){
   const note=$('note').value.trim(),status=+$('grade').value
   if(!del&&!note){$('feedback').textContent='請填寫判讀依據。';return}
   const next={...drafts}
   if(del)delete next[current];else next[current]={name:o.name,status,note,date:new Date().toISOString()}
   try{localStorage.setItem(storage,JSON.stringify(next));drafts=next;info();list();show(mode,false)}catch{$('feedback').textContent='無法寫入本機儲存空間'}
  }
  $('save').onclick=()=>update(false);$('undo').onclick=()=>update(true)
  $('export').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({revision:db.version,drafts},null,2)],{type:'application/json'}));a.download='atlas13-drafts.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
 }
 let gl,controls,cam,root,scene,models=[],boneLayer,loading=false
 const palette=[0xefe4cc,0xc2a4fe,0xf88168,0xffda62,0xf85b60,0xa2de71,0xff93aa,0x7bbfe9,0x98bcfe]
 const draw=()=>{if(gl&&popup.open)gl.render(scene,cam)}
 function resize(){if(!gl||!popup.open)return;const w=$('view').clientWidth,h=$('view').clientHeight;cam.aspect=w/h;cam.updateProjectionMatrix();gl.setSize(w,h);draw()}
 function mesh(i,ghost=false){
  const {v,f}=models[i],geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.BufferAttribute(v,3));geo.setIndex(new T.BufferAttribute(f,1));geo.computeVertexNormals()
  const o=objects[i],color=ghost?0xcbe1ff:$('tone').checked?colors[state(o)]:(i===current||o.parent===current)?0x41f4dc:/vein/i.test(o.name)?0x6bafff:palette[o.sys]
  const alpha=ghost?.12:i!==current&&[0,2,7,8].includes(o.sys)?.34:1
  const m=new T.Mesh(geo,new T.MeshStandardMaterial({color,side:T.DoubleSide,transparent:alpha<1,opacity:alpha,depthWrite:alpha===1}))
  m.userData.id=i;return m
 }
 async function init(){
  if(loading||ready)return
  loading=true
  try{
   const layers=await loadLayers(true)
   for(const m of layers.flat())models[m.serial]=m
   let j=db.base-Object.keys(fascia).length
   for(const [v,f] of Object.values(fascia))models[j++]={v:Float32Array.from(v,x=>x/1000),f:Uint32Array.from(f)}
   for(const src of [v8.meshes,v11.meshes,v12.meshes,v122])for(const [i,val] of Object.entries(src)){
    const [v,f]=src===v11.meshes?[val,models[i].f]:val
    models[i]={v:new Float32Array(v),f:new Uint32Array(f)}
   }
   gl=new T.WebGLRenderer({antialias:true,alpha:true});gl.setPixelRatio(Math.min(devicePixelRatio,1.6));$('view').append(gl.domElement)
   scene=new T.Scene();cam=new T.PerspectiveCamera(34,1,.01,1800);controls=new OrbitControls(cam,gl.domElement)
   controls.addEventListener('change',draw);root=new T.Group();boneLayer=new T.Group()
   const sun=new T.DirectionalLight(0xffffff,2);sun.position.set(3,6,6);cam.add(sun)
   scene.add(root,boneLayer,cam,new T.HemisphereLight(0xffffff,0x748098,1.8))
   objects.forEach(o=>{if(o.sys===0)boneLayer.add(mesh(o.id,true))})
   let down
   gl.domElement.addEventListener('pointerdown',e=>down=[e.clientX,e.clientY])
   gl.domElement.addEventListener('pointerup',e=>{
    if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>4)return
    const b=gl.domElement.getBoundingClientRect(),ray=new T.Raycaster()
    ray.setFromCamera(new T.Vector2(2*(e.clientX-b.left)/b.width-1,1-2*(e.clientY-b.top)/b.height),cam)
    const hit=ray.intersectObjects(root.children)[0]||(boneLayer.visible&&ray.intersectObjects(boneLayer.children)[0])
    if(hit)select(hit.object.userData.id)
   })
   ready=true;resize();new ResizeObserver(resize).observe($('view'));show(mode)
  }catch(e){$('msg').textContent='模型載入失敗，請確認網路與 WebGL 支援。仍可查閱資料。';console.error(e)}
  finally{loading=false}
 }
 function show(m='rel',fit=true,other=null){
  mode=m;if(!ready)return
  for(const a of root.children){a.geometry.dispose();a.material.dispose()}root.clear()
  const o=objects[current],route=path(o)
  const others=m==='pair'?[other??shown.find(i=>i!==current)]:m==='trace'?route:m==='solo'?[]:picked
  const raw=[...new Set([current,...others])].filter(i=>models[i])
  const branched=raw.some(i=>i>=db.base)
  const replaced=new Set(raw.map(i=>objects[i].parent).filter(i=>i!=null))
  shown=raw.filter(i=>!replaced.has(i)||i===current&&m==='pair')
  for(const i of shown)root.add(mesh(i))
  boneLayer.visible=$('bones').checked||m==='whole'
  if(fit){
   let bounds=new T.Box3()
   if(m==='whole')bounds.setFromObject(boneLayer)
   else if(m==='zoom'&&models[current])bounds.setFromObject(root.children[0])
   else bounds.setFromObject(root)
   if(bounds.isEmpty())bounds.setFromObject(boneLayer)
   const focus=bounds.getCenter(new T.Vector3()),size=bounds.getSize(new T.Vector3())
   cam.position.copy(focus).add(new T.Vector3(o.side==='右'?-.22:.22,.05,1).normalize().multiplyScalar(Math.max(size.x/cam.aspect,size.y,size.z,1.5)*2.05))
   controls.target.copy(focus);controls.update()
  }
  $('msg').textContent=(models[current]?branched?'含 V12.2 推估片段': 'V12 全身候選':'缺獨立模型，僅供區域參考')+' · '+shown.length+' 個物件'+(m==='trace'?' · 分支示意，非全程連通':'')+(!$('tone').checked&&models[current]?' · 青綠為所選':'')
  draw()
 }
 function select(i,r){
  current=i;const o=objects[i];region=r||(o.regions.includes(+$('region').value)?+$('region').value:o.regions[0])
  info();list();$('right').scrollTop=0;show('rel')
 }
 open=(i,p)=>{page=p;reset();resize();select(i,p?regionPage(p):null);init()}
 fields.forEach(k=>$(k).oninput=()=>{limit=60;list();$('list').scrollTop=0})
 $('exit').onclick=()=>popup.close();$('clear').onclick=reset
 for(const m of ['whole','zoom','rel','trace'])$(m).onclick=()=>show(m)
 $('isolate').onclick=()=>{$('bones').checked=false;show('solo')}
 $('bones').onchange=$('tone').onchange=()=>show(mode,false)
 popup.onclick=e=>{
  const b=e.target.closest('button');if(!b)return
  const d=b.dataset
  if(d.id13!=null)select(+d.id13)
  if((d.id13!=null||d.pair13!=null)&&innerWidth<760)popup.scrollTop=0
  if(d.pair13!=null)show('pair',true,+d.pair13)
  if(d.area13!=null)select(current,+d.area13)
  if(d.status13!=null){statusFilter=statusFilter===+d.status13?-1:+d.status13;list()}
  if(b.id==='more13'){limit+=80;list()}
  if(d.go13){popup.close();detail(d.go13)}
 }
 }
}
