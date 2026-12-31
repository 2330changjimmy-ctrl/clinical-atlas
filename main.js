import {setup13} from './atlas13'
import {review,localLinks} from "./validation"
import {active as usingChains,setupChains,setChains,routeLinks} from './chains'
import {createIcons, ListTree,CircleHelp, Search, Mic, Plus, Minus,Move,Scan,Rotate3d,ZoomIn, MousePointer2,ChevronRight,ChevronLeft,X,ArrowLeft,BookOpen} from 'lucide'
import {init} from './model'
import {all,groups,pages,locate,search} from './locations'
const $=sel=>document.querySelector(sel), $$=sel=>[...document.querySelectorAll(sel)]
const icon=i=>'<i data-lucide="'+i+'"></i>'
const paint=()=>createIcons({icons:{ListTree,CircleHelp,Search,Mic,Plus,Minus,Move,Scan,Rotate3d,ZoomIn,MousePointer2,ChevronRight,ChevronLeft,X,ArrowLeft,BookOpen}})
const labels=$('#labels'),tip=$('#tooltip'),dlg=$('dialog'),modal=$('#modal'),input=$('input'),results=$('#results'),notice=$('#notice'),mic=$('#mic')
let showLabels=true,timer,recognizer,model
const landmarks=[
 ['顳顎關節','顳顎','J',-7,164,7,169],['頸部','頸部','C',4,154,4,157],
 ['肩關節','肩部','S',-22,144,6,143],['胸椎與胸廓','胸背','T',10,133,9,133],
 ['手肘與前臂','手肘','E',-31,118,4,117],['腰薦與骨盆','腰薦','L',12,107,6,110],
 ['手腕與手指','手腕','WPD',-39,88,4,88],['髖臀與大腿','髖臀','H',15,92,6,82],
 ['膝關節','膝蓋','K',-13,53,8,55],['小腿','小腿','calf',14,34,4,39],
 ['腳踝與後足','腳踝','A',-15,8,3,15],['足部與腳趾','足部','FZ',15,3,15,8]
]
function overlay({W,H,k,project,zoom,angle,tilt,pan}){
 let mobile=W<681,small=H<235
 for(let b of $$('#views button')){
  let active=Math.cos(angle-Number(b.dataset.view)*Math.PI/2)>.98&&Math.abs(tilt)<.24
  b.classList.toggle('active',active);b.setAttribute('aria-pressed',active)
 }
 $('#pan').classList.toggle('active',pan);$('#pan').setAttribute('aria-pressed',pan)
 const [px,py]=project([0,0,0]),floor=$('#floor')
 floor.style.cssText='width:'+k*85+'px;height:'+k*85+'px;left:'+px+'px;top:'+py+'px;opacity:'+Math.max(0,1-3*Math.abs(tilt)-2*(zoom-1))
 $('.hints em').textContent=mobile?'雙指縮放':'滾輪縮放'
 input.placeholder=mobile?'輸入不適位置，如「右膝外側」':'輸入不舒服的位置，例如「右膝外側」'
 labels.innerHTML=''
 if(!showLabels||zoom>1.15||Math.abs(tilt)>.5||small)return
 let lines='',buttons=''
 let facing=Math.cos(angle),side=Math.abs(facing)<.42
 for(let [name,short,id,x,y,z,ty] of landmarks){
  const dir=Math.sign(x)
  const sx=side?Math.sign(Math.sin(angle))*Math.abs(x):x*Math.sign(facing)
  let [ax,ay]=project([sx,y,side?0:Math.sign(facing)*z])
  const reach=mobile?Math.min(W*.5-45,k*58):Math.min(W*.5-172,Math.max(k*63,Math.min(W*.208,305)))
  let ex=W/2+dir*reach,ey=H*.492+(90-ty)*k
  if(id==='J'&&!mobile&&H>=345){
   const ctrl=$('#views').getBoundingClientRect()
   if(ex-96<ctrl.right)ey=Math.max(ey,ctrl.bottom+20-$('#stage').getBoundingClientRect().top)
  }
  if(H<345&&['C','A','calf','L'].includes(id))continue
  if(H<345&&id==='J')ey=Math.max(ey,41)
  if(H<345&&id==='FZ')ey-=6
  if((ex-ax)*dir<13)ex=ax+dir*13
  if(ay<0||ay>H||ey<10||ey>H-6)continue
  let elbow=ax+dir*Math.min(Math.abs(ey-ay)+k*4,Math.abs(ex-ax)*.55)
  lines+='<path d="M'+ax+' '+ay+' L'+elbow+' '+ey+' H'+ex+'"/><circle cx="'+ex+'" cy="'+ey+'" r="1.8" fill="#75bccb"/>'
  buttons+='<button class="label '+(dir===-1?'left':'')+'" data-area="'+id+'" style="left:'+(ex+dir*(mobile?6:10))+'px;top:'+ey+'px">'+(mobile?short:name)+'</button><button class="spot" tabindex="-1" aria-label="'+name+'方位" data-area="'+id+'" style="left:'+ax+'px;top:'+ay+'px"></button>'
 }
 labels.innerHTML='<svg aria-hidden="true" fill="none" stroke="#60bdcf" stroke-opacity=".72" stroke-width="1" stroke-linejoin="round">'+lines+'</svg>'+buttons
}
function hide(){results.hidden=true;notice.hidden=true;tip.hidden=true}
function message(s,duration=4700){
 clearTimeout(timer);hide();notice.textContent=s;notice.hidden=false
 if(duration)timer=setTimeout(()=>notice.hidden=true,duration)
}
function hover(p,x,y){
 if(!p){tip.hidden=true;return}
 let hit=locate(p)
 tip.textContent=hit?hit.title:'此處未收錄'
 tip.hidden=false
 tip.style.left=Math.max(5,Math.min(x+15,$('#stage').clientWidth-tip.offsetWidth-8))+'px';tip.style.top=Math.max(0,y-46)+'px'
}
const terms={
 'Superior lateral brachial cutaneous nerve':'上外側臂皮神經','Inferior lateral brachial cutaneous nerve':'下外側臂皮神經','Medial brachial cutaneous nerve':'臂內側皮神經','Thyroid cartilage':'甲狀軟骨','Cricoid cartilage':'環狀軟骨','Arytenoid cartilage':'杓狀軟骨','Posterior cord of brachial plexus':'臂神經叢後束','Lateral cord of brachial plexus':'臂神經叢外側束','Medial cord of brachial plexus':'臂神經叢內側束','Musculocutaneous nerve':'肌皮神經','Long thoracic nerve':'長胸神經','Suprascapular nerve':'肩胛上神經','Dorsal scapular nerve':'肩胛背神經','Phrenic nerve':'膈神經','Biceps brachii':'肱二頭肌','Triceps brachii':'肱三頭肌','Trapezius muscle':'斜方肌','Latissimus dorsi muscle':'闊背肌','Deltoid muscle':'三角肌','Hip bone':'髖骨','Sacral plexus':'薦神經叢','Left kidney':'左腎','Right kidney':'右腎',
 'Spinal dura':'脊髓硬膜','White matter of spinal cord':'脊髓白質','White matter of telencephalon':'大腦白質','Median nerve':'正中神經','Radial nerve':'橈神經','Ulnar nerve':'尺神經','Sciatic nerve':'坐骨神經','Common fibular nerve':'腓總神經','Tibial nerve':'脛神經','Axillary nerve':'腋神經','Femoral nerve':'股神經','Roots of brachial plexus':'臂神經叢','Intercostal nerves':'肋間神經','Vagus nerve':'迷走神經','Spinal ganglion':'脊神經節','Anterior root of spinal nerve':'脊神經前根','Posterior root of spinal nerve':'脊神經後根','Scapula':'肩胛骨','Clavicle':'鎖骨','Sternum':'胸骨','Humerus':'肱骨','Radius':'橈骨','Ulna':'尺骨','Patella':'髕骨','Tibia':'脛骨','Fibula':'腓骨','Femur':'股骨','Sacrum':'薦骨','Calcaneus':'跟骨','Talus':'距骨','Mandible':'下顎骨','Medial meniscus':'內側半月板','Lateral meniscus':'外側半月板','Piriformis muscle':'梨狀肌','Pectoralis minor muscle':'胸小肌','Pectoralis major muscle':'胸大肌','Anterior scalene muscle':'前斜角肌','Middle scalene muscle':'中斜角肌','Posterior scalene muscle':'後斜角肌','Supraspinatus muscle':'棘上肌','Infraspinatus muscle':'棘下肌','Spleen':'脾臟','Liver':'肝臟','Stomach':'胃','Human skin':'體表'
}
setup13(terms,all,detail)
const safe=str=>str.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
function inspect(hits,item){
 let html='<p class="note">依視線由近至遠排列，每個結構列出一次。名稱沿用圖譜，方位依體表推估。</p>'
 if(item)html+='<h3>點擊位置</h3>'+itemRow(item)
 html+='<h3>視線穿過的結構</h3>'
 for(const {mesh:{name,id,serial}} of hits){
  const key=name.replace(/\.[lr]$/,''),term=terms[key]||(/deltoid muscle/i.test(key)?'三角肌':'')
  const side=name.endsWith('.l')?'左側':name.endsWith('.r')?'右側':''
  const related=term&&term.length>1?all.filter(p=>Object.values(p.rows).some(r=>r.includes(term))):[]
  html+='<details class="structure"><summary><small>'+side+' '+(names[id]||partNames[id])+'</small> '+term+' '+safe(key)+'</summary>'+(Number.isInteger(serial)?'<p>'+label15(serial)+'</p><button data-v13="'+serial+'">在驗收人體上查看</button>':'')+(related.length?'<p>清單中提及「'+term+'」的方位</p>'+related.map(itemRow).join(''):'<p>未找到對應的中文清單條目，可依點擊位置查詢。</p>')+'</details>'
 }
 panel('結構辨識',html,false)
}
function clickBody(p,hits=[]){
 if(hits.length&&$('#inspect').checked){
  inspect(hits,locate(p))
  return
 }
 const item=locate(p)
 if(item)detail(item.id)
 else message('此處沒有對應的假設頁。請從「部位清單」選擇鄰近位置。')
}
model=init($('canvas'),overlay,clickBody,hover,hide)
labels.addEventListener('wheel',e=>{
 e.preventDefault()
 $('canvas').dispatchEvent(new WheelEvent('wheel',{clientX:e.clientX,clientY:e.clientY,deltaY:e.deltaY,deltaMode:e.deltaMode}))
},{passive:false})
$('#views').onclick=e=>{if(e.target.dataset.view){hide();model.view(+e.target.dataset.view*Math.PI/2)}}
import {reason15} from './reason15'
import {loadLayers,currentLayers,setSource15,label15} from './layers'
const names=['骨骼系統','關節與韌帶','肌肉與肌腱','神經系統','心血管系統','淋巴系統','內臟與器官','體表區域']
const swatches=['#e3d2af','#c8b1ef','#f48c76','#ffd15c','#f17c7b','#9cdd94','#e8a0ab','#5fe1df']
$('main').insertAdjacentHTML('beforeend',`
<section id="systems" class="glass">
 <div class="sysHead"><button id="expand" aria-controls="options" aria-expanded="true">選擇系統 <span></span></button>
 <label><input id="stack" type="checkbox">疊加顯示</label></div>
 <div id="options">
 <div id="modes"><button id="clinical">臨床定位</button><button id="anatomical">解剖觀察</button><button id="validation">結構驗證</button></div>
 <div id="scope14" role="group" aria-label="解剖觀察範圍"><button id="whole14">整體觀察</button><button id="local14" aria-haspopup="dialog">局部觀察</button></div>
 <label class="src15">模型 <select id="source15"><option value="shared">V15 共用版 · 10 件初篩</option><option value="raw">原始圖譜</option></select></label>
 <small class="note15">位置待專業複核 · <a href="./adoption15.csv" download>採用清單 ↓</a></small>
 <button id="open13" data-v13="1400">全身解剖驗收 · V13</button>
 <div class="sysGrid">${[0,1,2,3,4,6,5,7,8].map(i=>'<button style="--dot:'+(swatches[i]||'#8ab8de')+'" data-layer="'+i+'">'+(names[i]||'方位參考')+'</button>').join('')}</div>
 <section id="tuning" hidden>
 <div class="tuneTitle"><strong>不透明度</strong><button id="resetLayers">還原預設</button></div>
 <div id="sliders"></div>
 <p id="skinNote" hidden>體表僅供定位，指尖與骨盆周圍可能與內部模型略有偏差。</p>
 <div id="neural">
 <label><input type="checkbox" checked data-part="3">腦及其他神經</label>
 <label><input type="checkbox" checked data-part="10">脊髓</label>
 <label><input type="checkbox" checked data-part="9">神經根與神經節</label>
 <label><input type="checkbox" checked data-part="11">皮神經</label>
 <label><input type="checkbox" data-part="8">脊髓硬膜</label>
 </div>
 <div class="inspectRow"><label><input type="checkbox" id="inspect">辨識結構</label><span id="quality"></span></div>
 </section>
 <div class="sysFoot"><a href="https://github.com/2330changjimmy-ctrl/clinical-atlas/blob/main/CREDITS.md" target="_blank" rel="noopener">模型來源 ↗</a><button id="showAll">顯示全部人體系統</button></div>
 </div>
</section>
<div id="layerStatus" role="status" hidden></div>`)
$("#validation").onclick=()=>review()
$("#whole14").onclick=()=>{if(!isAtlas())$("#anatomical").click()}
$('#source15').onchange=e=>{setSource15(e.target.value);apply()}
$("#local14").onclick=()=>review(true)
const sys=$('#systems'),stack=$('#stack'),statusEl=$('#layerStatus')
let selected=[7],data,pending,version=0
const compact=matchMedia('(max-width:1199px), (max-height:620px)')
function expand(open){
 $('#expand').setAttribute('aria-expanded',open)
 $('#options').hidden=!open
 sys.classList.toggle('closed',!open)
}
expand(!compact.matches)
compact.onchange=()=>expand(!compact.matches)
$('#expand').onclick=()=>expand($('#options').hidden)
document.addEventListener('pointerdown',e=>{if(compact.matches&&!sys.contains(e.target))expand(false)})
const levels={},partNames={8:'脊髓硬膜',9:'神經根與神經節',10:'脊髓',11:'皮神經'}
const isAtlas=()=>selected.some(id=>id!==7)
function level(id){
 if(id===0&&selected.length===1)return 100
 if(id===2&&usingChains())return levels[2]??100
 return levels[id]??(id===8?24:selected.length===1?100:[32,70,45,100,94,100,60,18][id])
}
setupChains({model,apply,all,closeMenu:()=>expand(false),
 related:(key,items)=>panel(key+' · 相關方位','<p class="note">依原始清單文字比對，不能據此推定病因。</p>'+items.map(itemRow).join(''),false),
 muscle:async()=>{stack.checked=true;expand(!compact.matches);await selectLayers([0,2])}
})
function apply(){
 setChains(selected.includes(2),currentLayers(data))
 if(!isAtlas()||!data)return
 const slider=$('[data-alpha="2"]')
 if(slider){slider.value=level(2);slider.nextElementSibling.value=level(2)+'%'}
 let options=selected.filter(i=>i!==3).map(i=>[i,level(i)/100])
 if(selected.includes(3)){
  for(const c of $$('[data-part]:checked')){
   let i=+c.dataset.part
   options.push([i,level(3)/100*(i===8?level(8)/100:1)])
  }
 }
 options.sort((a,b)=>a[0]-b[0])
 model.layers(selected,currentLayers(data),options)
}
function tune(){
 setChains(selected.includes(2),currentLayers(data))
 const atlas=isAtlas()
 $('main').classList.toggle('atlas',atlas)
 $('#clinical').setAttribute('aria-pressed',!atlas)
 $('#anatomical').setAttribute('aria-pressed',atlas)
 $('#whole14').setAttribute('aria-pressed',atlas)
 $('#tuning').hidden=!atlas
 $('#skinNote').hidden=!atlas||!selected.includes(7)
 $('#neural').hidden=!selected.includes(3)
 const controls=[...selected].sort()
 if(selected.includes(3)&&$('[data-part="8"]').checked)controls.push(8)
 $('#sliders').innerHTML=controls.map(i=>'<label><span>'+(names[i]||partNames[i])+'</span><input type="range" data-alpha="'+i+'" min="0" max="100" value="'+level(i)+'" '+(i===0&&selected.length===1?'disabled':'')+'><output>'+level(i)+'%</output></label>').join('')
}
$('#sliders').oninput=e=>{
 const el=e.target
 levels[el.dataset.alpha]=+el.value
 el.nextElementSibling.textContent=el.value+'%'
 apply()
}
$('#neural').onchange=e=>{
 if(!$$('[data-part]:checked').length)e.target.checked=true
 tune();apply()
}
function defaults(){
 for(const key in levels)delete levels[key]
 for(const c of $$('[data-part]'))c.checked=c.defaultChecked
}
$('#resetLayers').onclick=()=>{defaults();tune();apply()}
$('#clinical').onclick=()=>{showLabels=true;stack.checked=false;selectLayers([7]);if(compact.matches)expand(false)}
$('#anatomical').onclick=()=>{showLabels=false;stack.checked=true;defaults();selectLayers([0,3]);if(compact.matches)expand(false)}
function syncMenu(){
 tune()
 for(const b of $$('[data-layer]')){
  const i=+b.dataset.layer
  b.setAttribute('aria-pressed',i===8?showLabels:selected.includes(i))
 }
 $('#toggle').setAttribute('aria-checked',showLabels)
 $('#showAll').textContent=selected.length===8?'回到體表區域':'顯示全部人體系統'
 $('#expand span').textContent=selected.length>1?selected.length+' 層':names[selected[0]]
}
function reference(){
 showLabels=!showLabels;syncMenu();model.refresh()
}
async function selectLayers(ids){
 const seq=++version
 const internal=ids.some(i=>i!==7)
 if(internal!==selected.some(i=>i!==7))showLabels=!internal
 selected=ids;syncMenu();hide()
 statusEl.hidden=true
 if(internal&&!data){
  statusEl.textContent='正在載入 3D 解剖模型…';statusEl.hidden=false
  try{data=await (pending??=loadLayers())}
  catch{
   pending=null
   if(seq!==version)return
   selected=[7];showLabels=true;syncMenu()
   statusEl.textContent='解剖層載入失敗，請確認網路並使用新版瀏覽器，再點選系統重試。'
   model.layers([],null);return
  }
 }
 if(seq!==version)return
 statusEl.hidden=true
 if(internal)apply();else model.layers([],null)
}
$('.sysGrid').onclick=e=>{
 const b=e.target.closest('button');if(!b)return
 const i=+b.dataset.layer
 if(i===8)return reference()
 let ids=stack.checked?(selected.includes(i)?selected.filter(v=>v!==i):[...selected,i]):[i]
 if(i!==7&&!isAtlas()&&stack.checked)ids=[7,i]
 selectLayers(ids.length?ids:[7])
 if(compact.matches&&!stack.checked)expand(false)
}
stack.onchange=()=>{if(!stack.checked)selectLayers(selected.slice(-1))}
$('#showAll').onclick=()=>{
 stack.checked=selected.length!==8
 selectLayers(stack.checked?[7,6,1,2,4,3,5,0]:[7])
 if(compact.matches)expand(false)
}
syncMenu()

$('#toggle').onclick=reference
$('#plus').onclick=()=>model.adjust(1.38)
$('#minus').onclick=()=>model.adjust(1/1.38)
$('#pan').onclick=()=>{model.toggle();message($('#pan').getAttribute('aria-pressed')==='true'?'已切換為拖曳旋轉':'已切換為拖曳平移',1600)}
$('#reset').onclick=()=>{model.reset();hide()}

const files=['顳顎、頸部、肩關節與胸椎','手肘、前臂、手腕與手指','腰薦、骨盆、髖臀與大腿','膝、小腿、踝足與腳趾']
const groupName=g=>({WPD:'手腕、手掌與手指',FZ:'足部與腳趾',calf:'小腿',Knee:'膝關節'})[g]||groups.find(t=>t[1]===g)?.[0]||pages[g+'-01']?.group
const getGroup=g=>all.filter(p=>g==='calf'?p.id[0]==='K'&&+p.id.slice(1)>=24:g==='Knee'?p.id[0]==='K'&&+p.id.slice(1)<24:g.length===2&&/\d/.test(g)?p.id.startsWith(g):g.includes(p.id[0]))
function itemRow(p){
 return '<button class="row" data-page="'+p.id+'"><code>'+p.id+'</code><span>'+p.title+'</span>'+icon('chevron-right')+'</button>'
}
function panel(title,html,small=true,back=''){
 hide();stopVoice()
 dlg.className=small?'small':''
 modal.innerHTML='<div class="bar"><div>'+back+title+'</div><button class="close" aria-label="關閉" data-close>'+icon('x')+'</button></div><div class="content">'+html+'</div>'
 paint()
 if(!dlg.open)dlg.showModal()
 dlg.scrollTop=0
 $('.close').focus({preventScroll:true})
}
function catalog(){
 let list=groups.map(([title,g])=>'<button class="row" data-area="'+g+'"><span>'+title+'</span><small>'+getGroup(g).length+'</small>'+icon('chevron-right')+'</button>').join('')
 panel('部位清單 <small>'+all.length+' 個方位</small>','<div class="groupgrid">'+list+'</div><div class="tags">'+files.map((s,i)=>'<a target="_blank" rel="noopener" href="'+pdfUrl(i)+'">'+icon('book-open')+' '+s+' PDF</a>').join('')+'</div>',false)
}
const focusMap={J:[6,164,8,6,.76],C:[0,154,2,5,Math.PI],S:[19,143,0,4,.3],T:[0,133,0,3.4,Math.PI],E:[31,116,2,4.3],W:[38,92,2,10],P:[39,85,2,11],D:[40,80,2,9],WPD:[40,85,2,6],L:[0,105,-4,4,Math.PI],H:[11,87,-3,3.1,2.5],K:[14,42,2,2.7],Knee:[13,53,2,6],calf:[14,31,2,3.7,Math.PI],A:[15,8,2,7,1.3,.18],F:[15,4,12,8,0,1.2],Z:[15,2,18,13,0,1.4],FZ:[15,3,12,6.6,0,1.16]}
function focus(g){
 let [x,y,z,f,a=0,t=0]=focusMap[g]||focusMap[g[0]]
 dlg.close()
 model.view(a,f,[x,y,z],t)
}
function area(g){
 const list=getGroup(g)
 let sub=g==='WPD'?['W','P','D']:g==='FZ'?['F','Z']:g==='D'||g==='Z'?[1,2,3,4,5].map(i=>g+i):g==='K'?['Knee','calf']:[]
 panel(groupName(g)+' <small>'+list.length+' 個方位</small>','<div class="tags"><button data-focus="'+g+'">'+icon('zoom-in')+'放大模型對應區域</button></div>'+(sub.length?'<div class="tags">'+sub.map(a=>'<button data-area="'+a+'">'+groupName(a)+'</button>').join('')+'</div>':'')+list.map(itemRow).join(''),true,'<button data-all aria-label="回到部位清單">'+icon('arrow-left')+'</button>')
}
const urlCache={}
function pdfUrl(i){
 if(!window.pdfData)return i+'.pdf'
 if(!urlCache[i])urlCache[i]=URL.createObjectURL(new Blob([Uint8Array.from(atob(window.pdfData[i]),c=>c.charCodeAt(0))],{type:'application/pdf'}))
 return urlCache[i]
}
function detail(id){
 const p=pages[id],g=id.includes('-')?id.slice(0,2):id[0]
 let s='<article><div class="meta"><code>'+id+'</code>'+p.group+' · '+p.n+' 項假設<a target="_blank" rel="noopener" href="'+pdfUrl(p.file)+'#page='+p.page+'">PDF 第 '+p.page+' 頁 ↗</a></div><h2>'+p.title+'</h2><p class="sub">'+p.sub+'</p><p class="note">位置僅供建立假設，無法單獨確認或排除病因。順序不代表機率。</p>'
 s+=reason15(p)
 for(let [title,nums] of [['可能的局部與轉移來源',[1,2,3,4,5,6]],['重要疾病與損傷｜部分較少見',[10]],['可能影響症狀的因素',[7,8,9]]]){
  s+='<h3 class="'+(nums[0]===10?'warn':'')+'">'+title+'</h3>'
  for(let [key,value] of Object.entries(p.rows)){
   if(nums.includes(+key.slice(0,2)))s+='<div class="line"><strong>'+key+'</strong><span>'+value.split('·').map(v=>v.trim()).join('<i>·</i>')+'</span></div>'
  }
 }
 s+='<div class="tags"><button data-hyp13="'+id+'">在 3D 人體查看相關結構與待查項目</button></div>'
 s+='<div class="tags">'+localLinks(id)+'</div>'
 s+=routeLinks(p)
 if(p.rel.length)s+='<div class="tags"><small>相關位置</small>'+p.rel.map(r=>'<button data-page="'+r+'">'+r+' '+pages[r].title+'</button>').join('')+'</div>'
 const prev=all[all.indexOf(p)-1],next=all[all.indexOf(p)+1]
 s+='<div class="pages">'+(prev?.file===p.file?'<button data-page="'+prev.id+'">'+icon('chevron-left')+prev.id+'</button>':'')+'<button data-area="'+g+'">其他方位</button>'+(next?.file===p.file?'<button data-page="'+next.id+'">'+next.id+icon('chevron-right')+'</button>':'')+'</div></article>'
 panel('臨床假設<button class="revise" data-area="'+g+'">更換方位</button>',s,false,'<button data-close>'+icon('arrow-left')+'人體索引</button> ／ ')
}
document.addEventListener('click',e=>{
 const route=e.target.closest('[data-reason15]')
 if(route){
  const side=$('#side15').value
  if(!side){$('#side15').reportValidity();return}
  dlg.close()
  review(true,route.dataset.reason15,side)
  $('#inspect6').addEventListener('close',()=>{if(!dlg.open)dlg.showModal()},{once:true})
  return
 }
 const b=e.target.closest('[data-case144],[data-local144]')
 if(!b)return
 if(b.dataset.case144){$('#inspect6').close();detail(b.dataset.case144)}
 else {dlg.close();review(true,b.dataset.local144)}
})
$('#catalog').onclick=catalog
$('#help').onclick=()=>panel('使用說明','<div class="info"><h3>選擇系統</h3><p>選擇「肌肉與肌腱」後可開啟解剖分區、功能吊帶與筋膜經線。可跨分類複選、比對交集，或從組織名稱旁的數字查詢方位。路徑及箭頭為理論示意。選一個系統可單獨查看，勾選「疊加顯示」後可增減圖層。骨骼與其他圖層並用時會自動變成半透明。解剖模式使用同一套圖譜的姿勢，與首頁體表的四肢角度略有不同。「解剖觀察」預設疊加骨骼與神經，預設隱藏硬膜和體表。調整滑桿可改變各層不透明度，硬膜滑桿以神經層為基準。放大後自動載入高細節。皮神經依原始結構名稱分類，部分混合神經仍含皮支。勾選「辨識結構」後點選模型，可查看沿視線穿過的結構與對應位置。方位參考控制位置標示。點擊仍依體表位置開啟假設，不會判定是哪條神經或血管引起症狀。</p><p>淋巴層主要顯示淋巴結、脾臟和胸腺。各層均經簡化與概略對齊，不適合精密測量。<a href="https://github.com/2330changjimmy-ctrl/clinical-atlas/blob/main/CREDITS.md" target="_blank" rel="noopener">Z-Anatomy 模型來源與授權</a></p><h3>旋轉與縮放</h3><p>拖曳可上下、左右旋轉。將游標移到想看的位置並滾動滾輪，或用雙指開合。放大後可用平移按鈕、按住 Shift 拖曳或用雙指移動。按四角框重設視角。</p><h3>選擇方位</h3><p>點人體表面可開啟最近的方位，點發光圓點或標示可瀏覽該部位的方位清單，並可直接放大該區域。放大或俯仰角度較大時，標示會暫時隱藏。左右以模型本身為準，兩側共用的方位會開啟同一頁。</p><h3>語音與文字</h3><p>按麥克風並允許存取，說出「我的右膝外側很痛」等描述。語音辨識可能由瀏覽器傳送給服務供應商處理，請避免說出個人資料。也可以輸入位置或編號，例如 K05。</p><h3>資料範圍</h3><p>收錄四份分方位臨床假設清單，僅供臨床人員建立假設。模型以最近位置估算，請核對頁首方位。若症狀急重，請儘速就醫。</p><small>人體網格改製自 MakeHuman（CC0） · 圖示來自 Lucide</small></div>')
document.addEventListener('click',e=>{
 let el=e.target.closest('[data-page],[data-area],[data-close],[data-all],[data-focus]')
 if(!el)return
 const d=el.dataset
 if(d.focus)focus(d.focus)
 if(d.page)detail(d.page)
 if(d.area)area(d.area==='K'&&el.closest('#labels')?'Knee':d.area)
 if('close' in d)dlg.close()
 if('all' in d)catalog()
})
dlg.onclick=e=>{if(e.target===dlg)dlg.close()}
function suggest(submit=false){
 hide()
 if(!input.value.trim())return
 let matches=search(input.value)
 if(submit&&matches.length&&(matches.length===1&&matches[0][1]>=63||matches[0][1]===100&&matches[1][1]<100)){input.blur();detail(matches[0][0].id);return}
 results.innerHTML=matches.length?matches.map(([p])=>itemRow(p)).join(''):'<p>找不到這個位置。請試試「膝蓋」、「肩膀前面」或從部位清單選擇。</p><button class="row" data-all>瀏覽全部方位 '+icon('chevron-right')+'</button>'
 results.hidden=false;results.scrollTop=0;paint()
}
$('#query').onsubmit=e=>{e.preventDefault();suggest(true)}
input.oninput=()=>suggest()
input.onfocus=()=>suggest()
document.addEventListener('keydown',e=>{if(e.key==='Escape'){stopVoice();hide();input.blur()}})
function stopVoice(){
 if(recognizer){let r=recognizer;recognizer=null;r.abort();mic.classList.remove('live');mic.setAttribute('aria-label','語音輸入')}
}
mic.onclick=()=>{
 if(recognizer){stopVoice();hide();return}
 const SR=window.SpeechRecognition||window.webkitSpeechRecognition
 if(!SR){message('此瀏覽器不支援語音辨識，請改用 Chrome 或直接輸入位置。');return}
 try{
  const r=recognizer=new SR()
  r.lang='zh-TW';r.interimResults=true;r.continuous=false
  r.onresult=e=>{
   if(recognizer!==r)return
   let seg=e.results[e.resultIndex]
   input.value=seg[0].transcript
   if(seg.isFinal){stopVoice();suggest(true)}
  }
  r.onerror=e=>{
   if(recognizer!==r)return
   stopVoice()
   message(({'not-allowed':'請允許麥克風權限，並使用 HTTPS 或 localhost。','audio-capture':'找不到可使用的麥克風。','no-speech':'沒有聽到聲音，請再試一次。','network':'語音服務連線失敗。'})[e.error]||'語音服務無法使用。'+'請改用文字輸入。')
  }
  r.onend=()=>{if(recognizer===r){stopVoice();message('未辨識到位置，請再試一次或改用文字輸入。')}}
  r.start();mic.classList.add('live');mic.setAttribute('aria-label','停止語音輸入')
  message('正在聆聽，請說出位置，例如「右膝外側」。再按一次即可停止。',0)
 }catch{stopVoice();message('無法啟動語音辨識，請檢查麥克風權限或改用文字輸入。')}
}
paint()

