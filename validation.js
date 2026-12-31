import test152 from './trial152.json'
import records151 from './channels151.json'
import twenty from './update1420.json'
import fourteen from './update1414.json'
import thirteen from './update1413.json'
import twelve from './update1412.json'
import eleven from './update1411.json'
import next10 from './update1410.json'
import update149 from './trial149.json'
import merged from './merged148.json'
import neuro from './neuro147.json'
import shoulder from './local146.json'
import reviews from './review145.json'
import outlet from './outlet143.json'
import registry from './registry.json'
import study from './regional144.json'
import {pages} from './locations'
const regionModules=new Map(Object.entries(study.regions).map(([r,topics])=>[+r,{topics}]))
export const localLinks=id=>Object.entries(study.links).flatMap(([r,entries])=>entries.flatMap((s,t)=>s.split(' ').includes(id)?['<button data-local144="'+r+'-'+t+'">局部觀察 · '+study.regions[r][t][0]+'</button>']:[])).join('')
const localNames={579:"尺頭骨韌帶",1475:"正中與尺神經交通支",1499:"股神經前皮支",1493:"隱神經",1494:"隱神經小腿內側皮支",2410:"旋肱後靜脈",8:'第一蹠骨',62:'腓骨',64:'髕骨',66:'脛骨',78:'食指遠節指骨',88:'鉤骨',98:'食指中節指骨',102:'豌豆骨',111:'食指近節指骨',115:'橈骨',117:'舟狀骨',128:'尺骨',151:'枕骨',156:'蝶骨',158:'顳骨',164:'下顎骨',222:'第七肋',251:'寰椎 C1',264:'薦骨',445:'薦棘韌帶',447:'薦結節韌帶',591:'肩胛上橫韌帶',691:'腹股溝韌帶',770:'下直肌',788:'咬肌深部',790:'翼外肌下頭',796:'翼外肌上頭',798:'顳肌',986:'脛前肌',994:'縫匠肌',1006:'梨狀肌',1012:'髂肌',1014:'腰大肌',1038:'足拇外展肌',1064:'屈趾長肌',1066:'屈拇長肌',1070:'脛後肌',1140:'喙肱肌',1142:'指深屈肌',1144:'拇長屈肌',1148:'旋前圓肌深頭',1152:'尺側腕屈肌肱頭',1154:'指淺屈肌肱尺頭',1160:'旋前圓肌淺頭',1162:'尺側腕屈肌尺頭',1190:'肱三頭肌長頭',1220:'三角肌肩峰部',1226:'棘下肌',1230:'棘上肌',1232:'小圓肌',1234:'大圓肌',1272:'橫膈膜',1299:'踝屈肌支持帶',1311:'足底腱膜',1325:'腕屈肌支持帶',1339:'視神經',1455:'尺神經淺支',1461:'尺神經深支',1467:'正中神經掌側指固有支',1474:'正中神經掌側指總支',1481:'肋間神經',1507:'閉孔神經',1529:'腓深神經',1541:'足底外側神經',1542:'足底內側神經',1574:'陰部神經',1671:'視交叉',1969:'後肋間動脈',1974:'胸主動脈',2008:'腹主動脈',2227:'掌側指固有動脈',2245:'旋肱後動脈',2266:'脛前動脈',2289:'脛後動脈',2298:'膕動脈',2307:'股動脈',2440:'下腔靜脈胸段',2441:'下腔靜脈腹段',2465:'脛後靜脈',2476:'膕靜脈',2481:'股靜脈',2751:'食道',2769:'胃',2771:'肝'}

const opposite=new Map(registry.relations.filter(r=>r[3]==='名稱配對').map(([a,b])=>[a,b]))
import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {loadLayers,sharedLayers,release,extra,originalMode} from './layers'
import patch from './candidate.json'
import regional from './rules8.json'
import joined from './candidate12.json'
import latest from './candidate11.json'
import refined from './candidate8.json'
import follow from './follow8.json'
import originalHits from './detailHits.json'
import names from './structures.json'

import {mapping} from './muscles.json'
const areas=[
 ['斜角肌間隙',4,152,-1,12,/^Scalenus|^First rib|^(Roots|Superior trunk|Middle trunk|Inferior trunk) of brachial plexus|subclavian (artery|vein)/i],
 ['顳顎與頭部',6,164,2,17,/^Mandible|^Temporal bone|pterygoid muscle|^Masseter|^Facial nerve/i],
 ['頸椎',2,154,-3,15,/^Vertebra C|^Scalenus|^Roots of brachial|vertebral artery/i],
 ['肋鎖間隙',8,148,0,18,/^First rib|^Clavicle|^Subclavius|brachial plexus|subclavian (artery|vein)|^Axillary (artery|vein)/i],
 ['胸小肌下方',12,143,1,20,/^Pectoralis minor|^Scapula|brachial plexus|^Axillary (artery|vein)/i],
 ['肩胛與肩關節',16,144,-4,23,/^Humerus|^Scapula|^Supraspinatus|^Axillary nerve|^Suprascapular nerve/i],
 ['上臂',21,131,-3,26,/^Humerus|^Radial nerve|^Median nerve|^Brachial artery|triceps brachii/i],
 ['手肘與前臂',24,114,-2,17,/^Humerus|^Ulna\.|^Radius|^Ulnar nerve|^Median nerve|^Pronator teres|^Radial nerve/i],
 ['腕與手',28,90,3,15,/carpal bone|scaphoid|pisiform|hamate|flexor retinaculum|^Median nerve|^Ulnar nerve|^Radius|^Ulna\./i],
 ['胸廓',6,134,-6,28,/^(Sixth|Seventh|Eighth) rib|intercostal nerves|^Vertebra T[567]$|intercostal arteries/i],
 ['腹部與橫膈',0,121,0,35,/^Diaphragm|^Liver|^Stomach|abdominal aorta|inferior vena cava|esophagus/i],
 ['腰椎與腰叢',4,109,0,24,/^Vertebra L|^Psoas major|^Femoral nerve|^Obturator nerve|^Iliacus/i],
 ['骨盆底',4,90,-2,24,/^Hip bone|^Sacrum|pudendal nerve|levator ani|obturator internus/i],
 ['髖與臀',8,92,-4,24,/^Hip bone|^Sacrum|^Piriformis|^Sciatic nerve|^Femur/i],
 ['大腿與膝',9,46,-4,22,/^Femur|^Tibia\.|^Fibula\.|^Patella\.|^Popliteal (artery|vein)|^Tibial nerve|^Common fibular nerve/i],
 ['小腿',9,37,-4,20,/^Tibia\.|^Fibula\.|^Common fibular nerve|^Tibial nerve|^Soleus|^Deep fibular nerve/i],
 ['踝與足',8,7,-3,16,/^Talus|^Calcaneus|^Tibia\.|^Fibula\.|^Tibial nerve|^Posterior tibial artery|^Tibialis posterior/i],
 ['顳顎關節盤與咀嚼肌',5,165,2,13,null],
 ['顱神經與腮腺',4,164,3,17,null],
 ['枕下與椎動脈',3,162,-4,12,null],
 ['頸動脈與迷走神經',3,155,1,17,null],
 ['臂叢側支與後束',8,149,-1,23,null]
]
export const cn={'Scalenus anterior muscle':'前斜角肌','Scalenus medius muscle':'中斜角肌','Scalenus posterior muscle':'後斜角肌','First rib':'第一肋骨','Roots of brachial plexus':'臂神經叢根','Superior trunk of brachial plexus':'上幹','Middle trunk of brachial plexus':'中幹','Inferior trunk of brachial plexus':'下幹','subclavian artery':'鎖骨下動脈','subclavian vein':'鎖骨下靜脈','Axillary vein':'腋靜脈','Axillary artery':'腋動脈','Clavicle':'鎖骨','Subclavius muscle':'鎖骨下肌','Vertebral artery':'椎動脈','Pectoralis minor muscle':'胸小肌'}
Object.assign(cn,{"(Deep branch of transverse cervical artery)": "頸橫動脈深支", "Suprascapular nerve": "肩胛上神經", "Clavicular head of pectoralis major muscle": "胸大肌鎖骨頭", "Internal carotid artery": "頸內動脈", "Vagus nerve (X)": "迷走神經", "Glossopharyngeal nerve (IX)": "舌咽神經", "Accessory nerve (XI)": "副神經", "Internal jugular vein": "頸內靜脈", "Radial nerve": "橈神經", "Humerus": "肱骨", "Basilic vein": "貴要靜脈", "Ulnar nerve": "尺神經", "Superficial venous palmar arch": "掌淺靜脈弓", "Median nerve": "正中神經", "Anterior circumflex humeral artery": "旋肱前動脈", "Brachial veins": "肱靜脈", "Scapula": "肩胛骨", "Deep femoral artery": "股深動脈", "Femoral nerve": "股神經", "Pudendal nerve": "陰部神經", "Hip bone": "髖骨", "Lumbar veins": "腰靜脈", "Obturator nerve": "閉孔神經", "Obturator internus": "閉孔內肌", "Tibial nerve": "脛神經", "Talus": "距骨", "Middle genicular artery": "膝中動脈", "Common fibular nerve": "腓總神經", "Inferior lateral genicular artery": "膝下外側動脈", "Medial plantar artery": "足底內側動脈", "Medial plantar nerve": "足底內側神經", "Plantar arch": "足底弓", "Lateral plantar veins": "足底外側靜脈", "Lateral plantar nerve": "足底外側神經", "Posterior tibial veins": "脛後靜脈", "Subclavian nerve": "鎖骨下神經", "Omohyoid muscle": "肩胛舌骨肌", "Inferior thyroid artery": "甲狀腺下動脈", "Long thoracic nerve": "長胸神經", "Posterior cord of brachial plexus": "臂叢後束", "Axillary nerve": "腋神經", "Sciatic nerve": "坐骨神經", "Articular disc of temporomandibular joint": "顳顎關節盤", "Articular capsule of temporomandibular joint": "顳顎關節囊", "Mandible": "下顎骨", "Temporal bone": "顳骨", "Obliquus inferior capitis muscle": "下頭斜肌", "Obliquus superior capitis muscle": "上頭斜肌", "Rectus posterior major capitis muscle": "頭後大直肌", "Rectus posterior minor capitis muscle": "頭後小直肌", "Cauda equina": "馬尾", "Sacrum": "薦骨", "Piriformis muscle": "梨狀肌", "common carotid artery": "頸總動脈", "External carotid artery": "頸外動脈", "Brachial artery": "肱動脈", "Radial artery": "橈動脈", "Ulnar artery": "尺動脈", "Femoral artery": "股動脈", "Popliteal artery": "膕動脈", "Posterior tibial artery": "脛後動脈", "Anterior tibial artery": "脛前動脈", "Dorsalis pedis artery": "足背動脈"})
Object.assign(cn,{'Posterior division of inferior trunk of brachial plexus':'下幹後分支','Superficial palmar arch':'掌淺弓'})
const newHits=originalHits.filter(([a,b])=>!patch.meshes[a]&&!patch.meshes[b]).concat(patch.hits)
const fineHits=originalHits.filter(([a,b])=>!refined.meshes[a]&&!refined.meshes[b]).concat(refined.hits)
const latestHits=fineHits.filter(([a,b])=>!latest.meshes[a]&&!latest.meshes[b]).concat(latest.hits)
const joinedHits=latestHits.filter(([a,b])=>!joined.meshes[a]&&!joined.meshes[b]).concat(joined.hits)
const seamKeys=new Set(joined.review.flatMap(r=>r.seams.map(([i])=>[i,r.ids[0]].sort().join('-'))))
const stages=['8.1','8.2','9','10','11']
const systems=['頸部與胸廓出口','顱底、顳顎與深頸','肩胛至手指','胸腹、腰叢與骨盆','髖臀至踝足']
const groups='骨骼 關節韌帶 肌肉肌腱 神經 心血管 淋巴 內臟 體表'.split(' ')
const opts=a=>a.map((n,i)=>'<option value="'+i+'">'+n+'</option>').join('')
let box,enter,wanted,destination,requestedSide
export async function review(local=false,to=null,side=null){
 requestedSide=side
 destination=to
 wanted=local
 if(box){box.showModal();enter?.(local);return}
 box=document.createElement('dialog');box.id='inspect6';document.body.append(box)
 box.innerHTML='<p>正在讀取高細節模型…</p><button onclick="this.parentNode.close()">返回</button>';box.showModal()
 let data
 try{data=await loadLayers(true)}catch{box.innerHTML='<p>模型載入失敗，請重新整理後再試。</p><button onclick="this.parentNode.close()">返回</button>';return}
 box.innerHTML=`<div class="ihead"><b id="title6">結構驗證</b><span><span id="version6">原始圖譜</span></span><button id="quit6">返回索引 ×</button></div>
 <div class="ibody"><aside><div class="localOnly panel14">
 <select id="region6">${registry.regions.map((name,i)=>'<option value="'+(i+1)+'" '+(regionModules.has(i+1)?'':'disabled')+'>'+String(i+1).padStart(2,'0')+' · '+name+(regionModules.has(i+1)?'':'（未開放）')+'</option>').join('')}</select>
 <label for="model6">模型來源</label><select id="model6"><option value="0">原始圖譜</option><option value="4">V12 累積校正 · 待複核</option><option value="5">V14.3 片段 7 · 推估試調</option></select>
 <div id="bundle6" hidden><button id="swap6">試看 V14.7</button> <button id="cross6">分支切面</button><p id="desc6"></p><a href="./contacts147.csv" download>接觸對照 ↓</a></div>
 <div id="unified6">
 <strong>V14.20 ｜ 五區批次試調</strong>
 <p>局部試驗，未經解剖專業複核。下方說明沿用原檢查位置，請切換版本比對。</p>
 <button id="batch206">試看 V14.20</button> <a href="./review1420.csv" download>51 組複查 ↓</a>
 <p id="result206" aria-live="polite"></p>
 <details><summary>本輪比對資料</summary>
 <a href="./contacts1420.csv" download>相交變化 ↓</a>　<a href="./cross1420.csv" download>局部取樣 ↓</a><br>
 <a href="./branches1420.csv" download>分支追蹤 ↓</a>　<a href="./V1420.md">判讀報告</a></details>
 <p>選單末段為 V14.15 複核位置。選取後可對照 V14.14 與本輪試調。</p>
 <select id="spot6" aria-label="穿骨重點切面"><option value="">選擇切面 · 含 V14.15 複核…</option><option>隱神經與脛骨</option><option>脛後動脈與距骨</option><option>脛後動脈與脛骨</option><option>胸廓內動靜脈與胸骨</option><option>肋間神經與胸骨</option><option>肋間神經與第六肋骨</option><option>迷走神經與頸動脈</option><option>尺神經淺支與支持帶</option><option>股神經與股血管</option><option>第六肋後外側 · 靜脈、動脈、神經</option><option>深掌弓 · 鉤骨與屈肌腱</option></select>
 <a href="./audit1415.csv" download>五區取樣紀錄 ↓</a><br>
 <button id="try146">試看 V14.14</button> <a href="./ribs1414.csv" download>肋間肌層 ↓</a>
 <details><summary>V14.14 複核資料</summary>
 <a href="./arches1414.csv" download>四種掌弓 ↓</a>　<a href="./sternum1414.csv" download>胸骨後緣 ↓</a><br>
 <a href="./nerve1414.csv" download>神經與肌肉 ↓</a>　<a href="./links1414.csv" download>分支接觸 ↓</a>　<a href="./pieces1414.csv" download>連通片 ↓</a>
 </details>
 <button id="try136">試看 V14.13</button> <a href="./bundles1413.csv" download>肋間 18 段 ↓</a>　<a href="./cranial1413.csv" download>顱內 ↓</a><br>
 <button id="try126">試看 V14.12</button> <a href="./van1413.csv" download>肋間排列 ↓</a>　<a href="./wall1413.csv" download>胸壁 ↓</a><br>
 <button id="try106">試看 V14.10</button> <a href="./review1414.csv" download>51 組複查 ↓</a>
 <button id="try116">試看 V14.11</button> <a href="./palm1413.csv" download>掌弓深淺 ↓</a><br>
 <select id="pair106" aria-label="逐組複查" style="width:100%;margin:8px 0"><option value="">定位 51 組疑似相交…</option></select>
 <p id="detail106" aria-live="polite"></p>
 <a href="./contacts1414.csv" download>全身相交對照 ↓</a>　<a href="./layers1413.csv" download>局部取樣 ↓</a>　<a href="./chest1413.csv" download>胸廓 ↓</a><hr>
 <button id="new1496">試看 V14.9</button> <a href="./audit149.csv" download>55 組複核 ↓</a>
 <p id="warn1496" hidden>V14.9 保留原胸骨旁血管路徑。V14.10 僅試調左側胸廓內靜脈。</p>
 <a href="./sections149.csv" download>雙側取樣 ↓</a>　<a href="./after149.csv" download>試調後切面 ↓</a>　<a href="./changes149.csv" download>相交變化 ↓</a><br>
 <button id="merge6">試看 V14.8</button> <a href="./triage148.csv" download>1,241 組分類 ↓</a>

 <a href="./slices148.csv" download>130 組相鄰切面篩查 ↓</a><br>
 <a href="./compare148.csv" download>18 個物件的相交變化 ↓</a>
 </div>
 <div class="records147"><a href="./roots147.csv" download>臂叢辨識 ↓</a>　<a href="./bones147.csv" download>穿骨初篩 ↓</a></div>
 <div hidden id="shoulder6"><button id="switch6">試看 V14.6</button> <button id="bonecut6">肱骨切面</button><p id="status6"></p><a href="./local146.csv" download>下載切面紀錄 ↓</a></div>
 <div id="track6"><label for="part6">臂叢網格片段（編號非神經節段）</label>
 <select id="part6"><option value="0">全部片段</option>${['上幹鄰接','上幹鄰接','中幹鄰接','下幹鄰接','下幹鄰接','身分待查','身分待查'].map((t,i)=>'<option value="'+(i+1)+'">片段 '+(i+1)+' · '+t+'</option>').join('')}</select>
 <p id="result6"></p><button id="target6">定位片段</button> <a href="./outlet143.csv" download>核對表 ↓</a> <a href="./sections143.csv" download>切面 ↓</a> <a href="https://teachmeanatomy.info/neck/muscles/scalene/" target="_blank" rel="noopener">解剖參照 ↗</a></div></div><strong class="advanced14">觀察區域</strong><div class="ir"><select id="area6">${opts(areas.map(a=>a[0]))}</select><select id="side6"><option value="1">左側</option><option value="-1">右側</option></select></div>
 <div class="ir" id="compare6"><button id="source6" class="sel">原版</button><button id="draft6">V7</button><button id="fine6">V8</button><button id="latest6">V11</button><button id="join6">V12</button></div>
 <a href="./branches.html" target="_blank" rel="noopener" style="display:block;color:#65e9df;padding:6px 0">V12.2 神經分支試版 ↗</a>
 <select id="site6" aria-label="V12 接續部位">${opts(['V12 神經與血管接續',...joined.review.filter(r=>r.side===1).map(r=>r.label)])}</select>
 <div class="ir" hidden id="weld6"><select id="seam6" aria-label="定位接縫"></select><label><input id="rings6" type="checkbox" checked>接縫</label></div>
 <div class="ir"><select id="stage6" aria-label="分期檢查">${opts(['分期檢查 · V8.1 至 V11',...systems.map((n,i)=>'V'+stages[i]+' '+n)])}</select><button id="only6" aria-pressed="false">只看調整</button></div>
 <select hidden id="route6" aria-label="通道定位"></select><p id="note6"></p><select id="follow6" aria-label="追蹤 V7 新增相交"></select><div class="ir"><strong>組織疊加</strong><button id="empty6">清空</button><button id="reset6">還原</button></div>
 <select id="rel6" aria-label="分區比較"></select><p id="metric6"></p>
 <div id="chosen6"></div><div class="ir"><select id="group6"><option value="-1">全系統</option>${opts(groups)}</select><input id="search6" placeholder="名稱或 ID" aria-label="搜尋組織"></div><select id="found6" aria-label="組織"></select>
 <button id="add6">＋ 加入組織</button><p>共 2,902 個物件。可輸入英文名稱、編號或部分中文肌名。左右以人體為準。</p></aside>
 <section><div class="localOnly topicbar14"><span id="slot144"></span><select id="topic6" aria-label="觀察主題"></select><span id="sideSlot6"></span></div><div class="ir" id="tabs6"><button>3D</button><button>橫切</button><button>矢狀</button><button>冠狀</button></div>
 <div id="plot6"><canvas id="slice6"></canvas><span id="dir6"></span></div>
 <div class="ir"><label id="read6" for="pos6"></label><input type="range" id="pos6" step=".001"><button id="center6">置中</button></div>
 <div class="ir"><label><input type="checkbox" id="dots6" checked>相交點</label><label><input type="checkbox" id="fade6" checked>半透明</label><span id="count6"></span></div>
 <div class="localOnly" id="actions144"><button id="swap1526" hidden>試看 V15.2</button><button id="live1516" hidden>V15.1 通道複核</button><button id="checks144">方向與路徑</button><span id="cases144"></span></div>
 <div class="localOnly guide14"><p id="guide6"></p><p id="risk6"></p><button id="audit6">查看驗收紀錄</button></div>
 <select id="pair6" aria-label="定位相交點"></select><small>每對網格取一個接觸樣點。點選清單定位，切面僅標出同平面附近樣點。接觸可能來自正常附著，未相交也無法保證走向正確。</small></section></div>`
 const $=s=>box.querySelector('#'+s+'6'),items=[],sel=new Set(),off=new Set()
 let regionalView=false
 const topic=()=>regionModules.get(+$('region').value).topics[+$('topic').value]
 const sideHome=$('side').parentElement
 for(const el of [sideHome,$('compare'),box.querySelector('aside a[href*=branches]'),$('site'),$('weld'),$('stage').parentElement,$('route'),$('note'),$('follow'),$('rel'),$('metric'),$('pair'),box.querySelector('section small')])el.classList.add('advanced14')
 $('side').setAttribute('aria-label','人體側別')
 document.getElementById('slot144').append($('region'))
 $('region').setAttribute('aria-label','觀察區域')
 $('region').value=6
 $('topic').innerHTML=opts(study.regions[6].map(t=>t[0]))
 for(const layer of data)for(const m of layer)items[m.serial]={...m}
 for(const m of extra)items.push({...m})
 for(const [j,m] of items.entries()){
  const s=m.name.replace(/\.[lr]$/,'').replace(/^(Left|Right) /,'')
  m.sys=m.id>=8?3:m.id
  m.side=/\.l$|^Left /.test(m.name)?1:/\.r$|^Right /.test(m.name)?-1:0
  m.label=(m.side===1?'左 ':m.side?'右 ':'')+(registry.objects[j]?.alias||localNames[j]||localNames[opposite.get(j)]||cn[s]||({'Levator scapulae':'提肩胛肌','Second rib':'第二肋骨','Axis (C2)':'樞椎 C2','Vertebral vein':'椎靜脈','Spinal ganglion':'脊神經節','Anterior root of spinal nerve':'脊神經前根','Posterior root of spinal nerve':'脊神經後根','Serratus anterior muscle':'前鋸肌'}[s])||s.replace('Vertebra C','頸椎 C').replace('Vertebra L','腰椎 L').replace('Vertebra T','胸椎 T'))
  m.key=[j,m.name,m.label,...Object.keys(mapping).filter(k=>mapping[k].includes(s))].join(' ').toLowerCase()
  m.color=({2317:0x6caafa,2318:0x6caafa,2462:0x6caafa,2465:0x6caafa,2464:0x6caafa,2440:0x6caafa,2441:0x6caafa,2408:0x6caafa,2412:0x6caafa,740:0xff8b77,741:0xff8b77,742:0x49eddb,743:0x49eddb,744:0xc2a1ff,745:0xc2a1ff,2413:0x6caafa,2414:0x6caafa})[j]??(/vein/i.test(m.name)?0x6caafa:null)??[0xe3dbc9,0xbfa7ff,0xff8b77,0xffdf52,0xff4357,0x86df91,0xe89caa,0x81bbe4][m.sys]
 }
 let ruler=[],center,size,mode=0,point=null,shown=[],pairs=[],renderer,control
 const originals=items.slice(),drafts={}
 let hits=originalHits,trial=0,relations=[]
 for(const [j,[v,f]] of Object.entries(patch.meshes))drafts[j]={...items[j],v:new Float32Array(v),f:new Uint32Array(f)}
 const fine={}
 for(const [j,[v,f]] of Object.entries(refined.meshes))fine[j]={...items[j],v:new Float32Array(v),f:new Uint32Array(f)}
 const updated={...fine}
 for(const [j,v] of Object.entries(latest.meshes))updated[j]={...(fine[j]||items[j]),v:new Float32Array(v)}
 const repaired={...updated}
 for(const [j,[v,f]] of Object.entries(joined.meshes))repaired[j]={...(updated[j]||items[j]),v:new Float32Array(v),f:new Uint32Array(f)}
 const variant={...repaired}
 for(const [id,[v,f]] of Object.entries(shoulder.meshes))variant[id]={...items[id],v:new Float32Array(v),f:new Uint32Array(f)}
 const hits146=joinedHits.filter(([i,j])=>!(i in shoulder.meshes||j in shoulder.meshes)).concat(shoulder.hits)
 const use146=()=>regionalView&&+$('region').value===8&&+$('topic').value===1
 const neural={...repaired}
 for(const [id,[v,f]] of Object.entries(neuro.meshes))neural[id]={...items[id],v:new Float32Array(v),f:new Uint32Array(f)}
 const hits147=joinedHits.filter(([i,j])=>!(i in neuro.meshes||j in neuro.meshes)).concat(neuro.hits)
 const full={...variant}
 for(const j of Object.keys(neuro.meshes))full[j]=neural[j]
 for(const [j,[v,f]] of Object.entries(merged.meshes))full[j]={...items[j],v:new Float32Array(v),f:new Uint32Array(f)}
 const hits148=joinedHits.filter(([a,b])=>![a,b].some(j=>j in neuro.meshes||j in shoulder.meshes)).concat(merged.hits)
 const ninth={...full}
 for(const [j,[v,f]] of Object.entries(update149.meshes))ninth[j]={...items[j],v:new Float32Array(v),f:new Uint32Array(f)}
 const hits149=hits148.filter(([a,b])=>!(a in update149.meshes||b in update149.meshes)).concat(update149.hits)
 const tenth={...ninth}
 for(const [j,[v,f]] of Object.entries(next10.meshes))tenth[j]={...items[j],v:new Float32Array(v),f:new Uint32Array(f)}
 const hits10=hits149.filter(([a,b])=>!(a in next10.meshes||b in next10.meshes)).concat(next10.hits)
 const eleventh={...tenth}
 for(const [j,delta] of Object.entries(eleven.edits)){
  const m=tenth[j]||items[j],v=m.v.slice()
  for(let k=0;k<delta.length;k+=4)v.set(delta.slice(k+1,k+4),3*delta[k])
  eleventh[j]={...m,v}
 }
 const hits11=hits10.filter(([a,b])=>!(a in eleven.edits||b in eleven.edits)).concat(eleven.hits)
 const twelfth={...eleventh}
 for(const [j,delta] of Object.entries(twelve.edits)){
  const m=eleventh[j]||items[j],v=m.v.slice()
  for(let k=0;k<delta.length;k+=4)v.set(delta.slice(k+1,k+4),3*delta[k])
  twelfth[j]={...m,v}
 }
 const hits12=hits11.filter(([a,b])=>!(a in twelve.edits||b in twelve.edits)).concat(twelve.hits)
 const thirteenth={...twelfth}
 for(const [j,delta] of Object.entries(thirteen.edits)){
  const m=twelfth[j]||items[j],v=m.v.slice()
  for(let k=0;k<delta.length;k+=4)v.set(delta.slice(k+1,k+4),3*delta[k])
  thirteenth[j]={...m,v}
 }
 const hits13=hits12.filter(([a,b])=>!(a in thirteen.edits||b in thirteen.edits)).concat(thirteen.hits)
 const fourteenth={...thirteenth}
 for(const [j,delta] of Object.entries(fourteen.edits)){
  const m=thirteenth[j]||items[j],v=m.v.slice()
  for(let k=0;k<delta.length;k+=4)v.set(delta.slice(k+1,k+4),3*delta[k])
  fourteenth[j]={...m,v}
 }
 const hits14=hits13.filter(([a,b])=>!(a in fourteen.edits||b in fourteen.edits)).concat(fourteen.hits)
 const batch20={...fourteenth}
 for(const [j,delta] of Object.entries(twenty.edits)){
  const m=fourteenth[j]||items[j],v=m.v.slice()
  for(let k=0;k<delta.length;k+=4)v.set(delta.slice(k+1,k+4),3*delta[k])
  batch20[j]={...m,v}
 }
 const hits20=hits14.filter(([a,b])=>!(a in twenty.edits||b in twenty.edits)).concat(twenty.hits)
 const common15={}
 for(const m of sharedLayers(data).flat())if(m.serial in release.meshes)common15[m.serial]={...items[m.serial],...m}
 const hits15=originalHits.filter(([i,j])=>!(i in common15||j in common15)).concat(release.hits)
 const models152={...common15}
 for(const [id,[v,f]] of Object.entries(test152.meshes)){
  models152[id]={...items[id],v:new Float32Array(v),f:new Uint32Array(f),count:v.length/3}
 }
 const hits152=hits15.filter(([i,j])=>!(i in test152.meshes||j in test152.meshes)).concat(test152.hits)





 const plan147=()=>({
  '5-0':[[1376,1967,2359,740,728],154.3,2.6,.4,5,'迷走神經與總頸動脈表面已分離。部分路段偏內，鞘內位置待核。'],
  '12-1':[[1455,1475,1325,1461,1463,579,1476],90.2,26,3,4,'淺支與交通支共同向尺側試移。屈肌支持帶深淺關係仍待核。'],
  '20-0':[[1502,1499,1493,1494,2307,2481],88.1,7,4,7,'股神經與三組分支同步向外試移。部分血管相交仍在。']
 })[$('region').value+'-'+$('topic').value]
 const test143={...repaired}
 for(const j of [1400,1401])test143[j]={...repaired[j],v:new Float32Array(outlet[5][j].v)}
 let site=null
 function seams(){
  if(trial!==4||!site||!$('rings').checked||!shown.includes(site.ids[0]))return []
  return site.seams.filter(([id])=>shown.includes(id))
 }
 let active=null,records=[],only=false
 const desc=(d,c)=>c?'相交':d<.01?'小於 0.01 mm':d.toFixed(2)+' mm'
 const plot=$('plot'),canvas=$('slice'),ctx=canvas.getContext('2d'),scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.01,800),objects=new T.Group()
 scene.add(new T.HemisphereLight(0xffffff,0x869aae,1.8),objects)
 const light=new T.DirectionalLight(0xffffff,2);light.position.set(4,7,6);scene.add(light)
 try{
  renderer=new T.WebGLRenderer({alpha:true,antialias:true});plot.prepend(renderer.domElement)
  control=new OrbitControls(camera,renderer.domElement);control.addEventListener('change',()=>{if(mode===0&&box.open)renderer.render(scene,camera)})
 }catch{mode=2;$('tabs').firstElementChild.disabled=true}
 const axis=()=>[0,1,0,2][mode]
 function focus(){
  if(!control)return
  camera.zoom=1;control.target.fromArray(center);camera.position.fromArray(center).add(new T.Vector3(85*+$('side').value,18,90));control.update()
 }
 function rebuild(){
  for(const o of objects.children){o.geometry.dispose();o.material.dispose()}objects.clear()
  if(!renderer||mode)return
  for(const j of shown){
   const m=items[j],g=new T.BufferGeometry()
   g.setAttribute('position',new T.BufferAttribute(m.v,3));g.setIndex(new T.BufferAttribute(m.f,1));g.computeVertexNormals()
   const fade=$('fade').checked&&![3,4].includes(m.sys)
   objects.add(new T.Mesh(g,new T.MeshStandardMaterial({color:m.color,side:T.DoubleSide,transparent:fade,opacity:fade?.29:1,depthWrite:!fade})))
  }
  for(const [,,,ring] of seams()){
   const line=new T.LineLoop(new T.BufferGeometry().setFromPoints(ring.map(v=>new T.Vector3(...v))),new T.LineBasicMaterial({color:0x4effed,depthTest:false,transparent:true}))
   line.renderOrder=10;objects.add(line)
  }
  if($('dots').checked)for(const p of point?[point]:pairs){
   const dot=new T.Mesh(new T.SphereGeometry(size*.008,12,10),new T.MeshBasicMaterial({color:0xff49b4,depthTest:false,transparent:true}))
   dot.position.fromArray(p,2);dot.renderOrder=9;objects.add(dot)
  }
 }
 function draw(){
  const w=plot.clientWidth,h=plot.clientHeight
  if(!w||!h)return
  canvas.hidden=!mode
  if(renderer)renderer.domElement.hidden=!!mode
  $('pos').disabled=!mode;$('fade').disabled=!!mode
  const k=Math.min(w,h)/size
  if(!mode){
   $('dir').textContent='拖曳旋轉 · 滾輪縮放 · 右鍵平移'
   $('read').textContent='3D'
   renderer.setSize(w,h,false);camera.right=w/(2*k);camera.top=h/(2*k);camera.left=-camera.right;camera.bottom=-camera.top;camera.updateProjectionMatrix();renderer.render(scene,camera);return
  }
  const a=axis(),b=mode===2?2:0,c=mode===1?2:1,t=+$('pos').value
  $('dir').textContent=['','上方為前 · 圖右為人體左側','上方為頭 · 圖右為前','上方為頭 · 圖右為人體左側'][mode]
  $('read').textContent='XYZ'[a]+' '+t.toFixed(2)
  canvas.width=w*2;canvas.height=h*2;ctx.scale(2,2)
  const X=x=>w/2+k*(x-center[b]),Y=y=>h/2-k*(y-center[c])
  $('dir').textContent+= ' · 點兩處估距'
  for(const j of shown){
   const {v,f,color}=items[j];ctx.strokeStyle='#'+color.toString(16).padStart(6,'0');ctx.lineWidth=1.8;ctx.beginPath()
   for(let i=0;i<f.length;i+=3){
    let first=true
    for(let q=0;q<3;q++){
     const u=3*f[i+q],l=3*f[i+(q+1)%3]
     if((v[u+a]<t)===(v[l+a]<t))continue
     const r=(t-v[u+a])/(v[l+a]-v[u+a]),x=X(v[u+b]+r*(v[l+b]-v[u+b])),y=Y(v[u+c]+r*(v[l+c]-v[u+c]))
     if(first)ctx.moveTo(x,y);else ctx.lineTo(x,y);first=false
    }
   }ctx.stroke()
  }
  for(const [,,,ring] of seams()){
   const line=new T.LineLoop(new T.BufferGeometry().setFromPoints(ring.map(v=>new T.Vector3(...v))),new T.LineBasicMaterial({color:0x4effed,depthTest:false,transparent:true}))
   line.renderOrder=10;objects.add(line)
  }
  if($('dots').checked)for(const p of point?[point]:pairs)if(Math.abs(p[a+2]-t)<.025){
   ctx.strokeStyle='#ff49b4';ctx.beginPath();ctx.arc(X(p[b+2]),Y(p[c+2]),6,0,7);ctx.stroke()
  }
  if(ruler.length){
   ctx.strokeStyle='#fff';ctx.lineWidth=1.5;ctx.beginPath()
   ruler.forEach(([x,y],i)=>{ctx.strokeRect(x-3,y-3,6,6);if(i)ctx.lineTo(x,y);else ctx.moveTo(x,y)});ctx.stroke()
   if(ruler.length===2){
    const [[x,y],[u,v]]=ruler
    $('dir').textContent='平面距離約 '+(Math.hypot(x-u,y-v)/k*1710.5/180).toFixed(1)+' mm · 模型估算，點一下重測'
   }
  }
 }
 function tab(i){ruler=[];
  mode=i;Array.from($('tabs').children).forEach((e,j)=>e.classList.toggle('sel',i===j))
  const a=axis(),s=$('pos');s.min=center[a]-size/2;s.max=center[a]+size/2;s.value=center[a]
  rebuild();draw()
 }
 function refresh(){
  if(regionalView){
   segment();summary144()
   const activeIds=[...sel].filter(i=>!off.has(i)&&i in twenty.edits)
   $('result20').textContent=trial===17?'V15.2 試調 · '+(warning152[key151()]||'本區沿用共用版'):trial>=16?'共用版 · '+([...sel].filter(i=>!off.has(i)&&i in common15).map(i=>items[i].label).join('、')||'此範圍沿用原圖')+' · 待複核':trial===15?(activeIds.length?'本輪調整 · '+activeIds.map(i=>items[i].label).join('、'):'目前可見結構沿用 V14.14 位置。'):'目前為對照版本。'
   if(pair10.value&&trial>=14&&trial<=15){
    const [a,b,,status]=(trial===15?twenty:fourteen).stats[+pair10.value]
    detail10.textContent=(trial===15?'V14.14 → V14.20':'V14.13 → V14.14')+' 骨內頂點 '+a+' → '+b+' ｜ '+status
   }
  }
  point=null;ruler=[];shown=[...sel].filter(i=>!off.has(i));pairs=hits.filter(([i,j])=>shown.includes(i)&&shown.includes(j))
  const all=pairs.length
  if(trial>=4&&trial<16)pairs=pairs.filter(([a,b])=>!seamKeys.has([a,b].sort().join('-')))
  $('count').textContent=(regionalView?'相交不代表壓迫 · ':'')+pairs.length+' 對相交'+(all>pairs.length?' · '+(all-pairs.length)+' 接縫':'')
  $('metric').hidden=!$('rel').value||$('rel').value==='0'||shown.length!==2||!relations[+$('rel').value-1]?.slice(1,3).every(j=>shown.includes(j))
  $('pair').innerHTML=opts(['定位相交樣點…',...pairs.map(([i,j])=>items[i].label+' × '+items[j].label)])
  $('chosen').replaceChildren()
  for(const j of sel){
   const line=document.createElement('label'),m=items[j];line.title=j+' '+m.name
   line.innerHTML='<input type="checkbox" '+(off.has(j)?'':'checked')+'><i style="background:#'+m.color.toString(16).padStart(6,'0')+'"></i>'
   line.append(m.label);line.firstChild.onchange=e=>{e.target.checked?off.delete(j):off.add(j);refresh()}
   if(regionalView){
    const audit=document.createElement('button')
    audit.dataset.v13=j;audit.textContent='驗收';audit.title=m.label+' · #'+j
    audit.setAttribute('aria-label',m.label+' 驗收紀錄')
    const row=document.createElement('div');row.className='row14';row.append(line,audit);$('chosen').append(row)
   }else $('chosen').append(line)
  }
  rebuild();draw()
 }
 function message(){
  const i=+$('area').value
  const record=follow[+$('follow').value-1]
  if(site){
   $('note').textContent=trial===4?'V12 教學假設 · 青綠線為共邊接縫。可選接縫放大，切換 V11 比對。未驗證生理功能。':'同位置對照 · 切換 V12 顯示重建接縫。'
  }else if(active){
   const [stage,title,kind,side,a,b,x,y,h,k]=active
   $('note').textContent=title+' · '+side+' · '+kind+'　V8 '+desc(x,h)+' ／ V11 '+desc(y,k)+'。'+(kind==='接續'?'表面接觸不能證明連續。':'相交可能是正常接觸，分離也不保證走向正確。')
  }else $('note').textContent=record?'定位於 V7 樣點。V8 '+record[5]+'。切換版本可在同一切面對照。':
   trial===4?'V12 局部接續試版 · 選擇上方接續部位。分期檢查仍比較 V8 與 V11。':
   trial===3?'V11 累積試版 · 含 V8.1 至 V11 調整。選擇分期檢查，定位 V8 樣點或最近點中點。尚待解剖複核。':
   trial===2?'教學試版 · V7 新增的 44 對相交中，33 對已分離，11 對保留。椎動脈與部分根片段仍相交，尚待解剖複核。':
   trial>=16?'共用版 · 僅指定骨面通過幾何初篩。':trial?'V7 教學試版 · 相較原版新增 44 對相交，含預期接續。':i?'選取配對比較四版的表面最短距離。':'切換矢狀面與 V11，觀察臂叢根和前、中斜角肌的關係。'
  $('version').textContent=['原始圖譜','V7 · 待複核','V8 · 待複核','V11 · 待複核','V12 · 待複核','V14.3 · 推估','V14.6 · 血管試調','V14.7 · 神經試調','V14.8 · 整合試調','V14.9 · 待複核','V14.10 · 待複核','V14.11 · 待複核','V14.12 · 待複核','V14.13 · 待複核','V14.14 · 待複核','V14.20 · 試調','V15 共用 · 待複核','V15.2 · 局部試調'][trial]
  for(const [index,name] of ['source','draft','fine','latest','join'].entries()){
   const on=trial===index
   $(name).classList.toggle('sel',on);$(name).setAttribute('aria-pressed',on)
  }
 }
 function segment(){
  const id=+$('side').value===1?1401:1400
  const base=trial===17?models152:trial>=16?originals:trial===5?test143:trial>=4?repaired:originals
  const rec=trial===17?test152.roots[id]:outlet[trial>=16?0:trial>=6?4:trial][id],n=+$('part').value,part=rec.parts[n-1]
  const visible=+$('region').value===6&&+$('topic').value===0
  $('track').hidden=!visible
  for(const j of [1400,1401])items[j]=base[j]
  let list=trial===17?hits152:trial>=16?hits15:trial===15?hits20:trial===14?hits14:trial===13?hits13:trial===12?hits12:trial===11?hits11:trial===10?hits10:trial===9?hits149:trial===8?hits148:trial===0?originalHits:trial===6?hits146:trial===7?hits147:joinedHits
  const config=plan147()
  $('bundle').hidden=!config
  if(config){
   $('swap').textContent=[15,14,13,12,11,10,9,8,7].includes(trial)?'對照 V12':'試看 V14.7'
   $('desc').textContent=[15,14,13,12,11,10,9,8,7].includes(trial)?'推估試調 · '+config[5]:'使用同一切面比較 V12 與試調模型。'
  }
  $('shoulder').hidden=!use146()
  if(use146()){
   $('switch').textContent=[15,14,13,12,11,10,9,8,6].includes(trial)?'對照 V12':'試看 V14.6'
   $('status').textContent=[15,14,13,12,11,10,9,8,6].includes(trial)?'推估位置 · 兩條血管與骨面已分離，仍須核對分支與孔內走向。':'原始與 V12 的旋肱後動、靜脈均與肱骨相交。'
  }
  if(trial>=16&&use146())$('status').textContent='旋肱後動靜脈已通過肱骨表面初篩，四邊孔走向待核。'
  if(trial===5)for(const j of [1400,1401]){
   const unique=new Map(outlet[5][j].hits.map(e=>[e[1],e]))
   list=list.filter(([a,b])=>a!==j&&b!==j).concat([...unique.values()])
  }
  if(visible&&part){
   items[id]={...base[id],f:new Uint32Array(part.f),label:base[id].label+' · '+n,color:0xffdf52}
   list=list.filter(([a,b])=>a!==id&&b!==id).concat(part.hits)
  }
  hits=list
  if(!visible)return
  const sum=names=>names.reduce((s,key)=>rec.order[key].map((x,j)=>x+s[j]),[0,0,0]).join(' ／ ')
  const names=Object.keys(rec.order)
  $('target').disabled=!n
  $('result').textContent=n>5?'與'+part.hits.map(e=>items[e[1]].label).join('、')+'相交。未與三幹直接相交。':
    '順序符合 ／ 待查 ／ 邊界不足\n'+(n?'片段 '+n:'主段 1–5')+'　'+sum(n?[names[n-1]]:names.slice(0,5))+'\n動脈　'+sum([names[5]])+'\n靜脈　'+sum([names[6]])
  if(n>5){
   $('guide').textContent='片段 6 鄰近 C3、C4，片段 7 鄰近 C4、C5。兩者均與中斜角肌相交，無直接接觸三幹，身分待查。以矢狀面觀察中斜角肌與 C4 附近。'
   $('risk').textContent=trial===5?'僅試調片段 7 中段，仍與中斜角肌相交。左側與 C4 幾乎貼合，無法證明解剖正確。':'片段 7 與 C4 及提肩胛肌相交。切換 V14.3 查看推估變化。'
  }else{
   $('guide').textContent=n?['','推估 C5 → 上幹','推估 C6 → 上幹','推估 C7 → 中幹','推估 C8 → 下幹','推估 T1 → 下幹'][n]+' · 依鄰近椎骨及幹接觸推估，未逐根證實。':topic()[3]
   $('risk').textContent=topic()[4]+' 取樣數不代表整段或病人的檢查結果。'
  }
 }
 function compare(on){
  $('detail10').hidden=on!==15&&on!==14&&on!==13
  $('batch20').textContent=on===15?'對照 V14.14':'試看 V14.20'
  $('batch20').setAttribute('aria-pressed',String(on===15))
  $('try14').textContent=on===14?'對照 V14.13':'試看 V14.14'
  $('try13').textContent=on===13?'對照 V14.12':'試看 V14.13'
  $('try12').textContent=on===12?'對照 V14.11':'試看 V14.12'
  $('try11').textContent=on===11?'對照 V14.10':'試看 V14.11'
  $('try10').textContent=on===10?'對照 V14.9':'試看 V14.10'
  $('new149').textContent=on===9?'對照 V14.8':'試看 V14.9'
  $('warn149').hidden=on!==9
  $('merge').textContent=on===8?'對照 V12':'試看 V14.8'
  trial=on;hits=[originalHits,newHits,fineHits,latestHits,joinedHits,joinedHits,hits146,hits147,hits148,hits149,hits10,hits11,hits12,hits13,hits14,hits20,hits15,hits152][on]
  for(const j of new Set([...Object.keys(batch20),...Object.keys(models152),...Object.keys(drafts)]))items[j]=[originals,drafts,fine,updated,repaired,test143,variant,neural,full,ninth,tenth,eleventh,twelfth,thirteenth,fourteenth,batch20,common15,models152][on][j]||originals[j]
  message();refresh()
  if(regionalView&&on===16&&key151() in warning152)$('risk').textContent=hints151[key151()]

 }
 $('source').onclick=()=>compare(0)
 $('draft').onclick=()=>compare(1)
 $('fine').onclick=()=>compare(2)
 $('latest').onclick=()=>compare(3)
 function clearSite(){
  site=null;$('weld').hidden=true;$('site').value=0
 }
 function zoomSeam(){
  const joint=site.seams[+$('seam').value-1]
  center=joint?joint[2].slice():site.center.slice()
  size=joint?Math.max(1.1,site.size*.36):site.size
  point=null;focus();tab(mode)
 }
 function loadSite(k,on=4){
  if(!k){preset();return}
  const side=+$('side').value
  $('area').value=[21,14,20,8,16][k-1]
  preset();site=joined.review.filter(r=>r.side===side)[k-1]
  $('site').value=k;$('weld').hidden=false;$('rel').hidden=true
  $('seam').innerHTML=opts(['全部接縫',...site.seams.map(([i,n])=>items[i].label+' · '+n+' 邊')])
  sel.clear();off.clear();site.ids.forEach(i=>sel.add(i))
  compare(on);zoomSeam()
 }
 $('join').onclick=()=>{if(site)compare(4);else loadSite(1)}
 $('site').onchange=()=>loadSite(+$('site').value)
 $('seam').onchange=zoomSeam
 $('rings').onchange=()=>{rebuild();draw()}
 function leaveRoute(){
  clearSite()
  active=null;$('stage').value=0;$('route').hidden=true;$('rel').hidden=false
 }
 function locate(){
  active=records[+$('route').value]
  if(!active)return
  const [,section,,side,a,b,,,,,x,y,z]=active
  const zone={'臂叢與椎動脈':0,'肋鎖與鎖骨下血管':3,'顱底與枕下':19,'顳顎與顏面':17,'深頸部':20,'肩胛與腋窩':5,'上臂與肘前':6,'前臂與手腕':7,'掌弓與指神經':8,'胸廓與橫膈':9,'腹部與腎血管':10,'腰叢與骨盆底':11,'薦叢分支與骨盆出口':12,'髖臀與大腿':13,'膝窩與小腿':15,'踝管與足底':16}
  $('area').value=zone[section]??0;$('rel').hidden=true
  $('rel').value=0;$('follow').value=0
  sel.clear();off.clear();sel.add(a);sel.add(b)
  center=[x,y,z];size=9;message();focus();refresh();tab(mode)
 }
 function stage(){
  clearSite()
  const k=+$('stage').value
  if(!k){preset();return}
  const side=+$('side').value===1?'左':'右'
  records=latest.routes.filter(r=>r[0]===stages[k-1]&&(r[3]===side||r[3]==='共用')&&(!only||r[8]!==r[9]))
  records.sort((a,b)=>(b[8]-b[9])-(a[8]-a[9]))
  $('route').hidden=false
  $('route').innerHTML=opts(records.map(([,title,kind,,a,b,,,h,t],i)=>(i+1)+'/'+records.length+' '+(h!==t?'已分離':kind==='接續'&&!t?'接續待查':kind)+' · '+title+' · '+items[a].label+' × '+items[b].label))
  if(!records.length){$('route').innerHTML=opts(['此側無調整，請關閉篩選']);active=null;sel.clear();off.clear();message();refresh();return}
  compare(3);locate()
 }
 $('route').onchange=locate
 $('stage').onchange=stage
 $('only').onclick=()=>{
  only=!only;$('only').classList.toggle('sel',only);$('only').setAttribute('aria-pressed',only)
  if(!+$('stage').value)$('stage').value=1
  stage()
 }
 $('follow').innerHTML=opts(['追蹤 V7 新增相交 · 44 組',...follow.map(([a,b,x,y,z,status])=>status+' · '+items[a].label+' × '+items[b].label)])
 $('follow').onchange=()=>{
  const r=follow[+$('follow').value-1]
  if(!r){preset();return}
  const [a,b,x,y,z]=r
  $('side').value=x>0?1:-1
  $('area').value=y<149?3:0
  const saved=$('follow').value
  preset();$('follow').value=saved
  sel.clear();off.clear();sel.add(a);sel.add(b)
  center=[x,y,z];size=8;message();focus();refresh();tab(mode)
 }
 $('rel').onchange=()=>{
  const row=relations[+$('rel').value-1]
  if(!row){preset();return}
  leaveRoute();$('follow').value=0;message()
  const [,a,b,x,y,h,k,l,m]=row
  const current=latest.dist[a+'-'+b]
  $('metric').textContent='全物件最短距離 · 原版 '+desc(x,h)+' ／ V7 '+desc(l,m)+' ／ V8 '+desc(y,k)+' ／ V11 '+desc(...current)+'。接觸不代表連續或正確。'
  sel.clear();off.clear();sel.add(a);sel.add(b)
  const [,u,v,w,d]=areas[+$('area').value];size=d;center=[u*+$('side').value,v,w]
  focus();refresh();tab(mode)
 }
 const checks=document.createElement('dialog')
 checks.id='report144';document.body.append(checks)
 const relevant=rows=>rows.filter(([r,t,v,s])=>r===+$('region').value&&t===+$('topic').value&&v===(trial&&trial<16?4:0)&&(r===16||s===+$('side').value))
 const checkBtn=box.querySelector('#checks144')
 const reviewKey=()=>[$('region').value,$('topic').value,trial&&trial<16?4:0,$('side').value].join('-')
 const notes={
  '6-0':'逐片核對兩肌邊界。點入優先查看待查切面。片段編號不代表神經節段。切換模型來源比較原始與 V12。',
  '6-1':'舊切面合併前後肋弧。此處分開前弧，核對截面中心排列，無法推論間隙是否足夠。',
  '5-0':'典型頸內靜脈偏外，迷走神經多在兩血管之間偏後。比較不同高度，注意分叉與前後重疊。',
  '7-0':'合併查看神經、肩胛骨與肩胛上橫韌帶。表面接觸不保證神經纖維相連。',
  '8-1':'核對小圓肌、大圓肌、肱三頭肌長頭及肱骨之間的腋神經和旋肱後動脈。跨面不保證通過孔內。',
  '20-0':'腹股溝韌帶下方典型順序為神經、動脈、靜脈。往遠端須另辨分支。',
  '12-1':'以淺支截面中心的橫向位置對照屈肌支持帶。掌背以圖譜前後軸近似，須考慮手掌旋轉及支持帶分片。'
 }
 const key151=()=>[$('region').value,$('topic').value].join('-')
 const live151=()=>(trial===17?test152.records:records151)[key151()+'_'+$('side').value]
 const warning152={
  '6-0':'試調第 1、2 片段，保留與上幹的表面接觸。第 1 與 7 片段不再相交，身分及連續性待核。第 3、6、7 仍與中斜角肌相交。',
  '23-0':'脛後動脈與脛神經聯合試調。每側 30 層中 15 層的動脈投影較神經靠前，仍需核對分支與支持帶。'
 }
 $('swap152').onclick=()=>{$('model').value=trial===17?16:17;$('model').onchange()}
 const hints151={
  '6-0':'主段 1–3 仍與中斜角肌相交。1–5 接觸上、上、中、下、下幹，接觸無法確認節段身分。6、7 未見與三幹直接相交。',
  '5-0':'分開核對內外與前後。靠近血管分叉時單一中心可能失真，模型沒有獨立的頸動脈鞘。',
  '12-1':'淺支和主幹、深支均有表面相交。支持帶掌側關係未通過初篩，管頂與鉤骨鉤未獨立分段。',
  '20-0':'韌帶覆蓋處與下方排列分開判讀。遠端神經分支會散開，勿把遠端排列變化直接視為錯位。',
  '23-0':'沿屈肌支持帶的局部方向比較前後。動脈與神經次序待查。靜脈合併建模，未逐支辨識。'
 }
 $('live151').onclick=()=>{
  const key=key151(),list=live151(),ver=trial===17?'V15.2':'V15.1',hint=(trial===17?warning152:hints151)[key]
  if(!list||trial<16)return
  checks.innerHTML='<header><b>'+ver+'　'+topic()[0]+' · '+$('side').selectedOptions[0].text+'</b><button id="back144">關閉 ×</button></header><p>'+hint+'</p><p>左至右為符合、待查、缺界的取樣數。點選一列查看代表切面，優先顯示待查處。取樣只檢查所列方向，無法證實通道完整或判斷壓迫。</p>'+
   list.map(([name,,,,,,counts],i)=>'<button data-slice151="'+i+'">'+name+'<small>'+counts.join(' ／ ')+'</small></button>').join('')+
   (trial===17?'<a href="./sections152.csv" download>逐切面 ↓</a>　<a href="./summary152.csv" download>共用版比較 ↓</a>　<a href="./impact152.csv" download>周圍相交 ↓</a>':
   '<a href="./sections151.csv" download>逐切面 ↓</a>　<a href="./summary151.csv" download>試調比較 ↓</a>　<a href="./impact151.csv" download>周圍相交 ↓</a>')
  checks.onclick=e=>{
   const b=e.target.closest('button');if(!b)return
   checks.close();if(!b.hasAttribute('data-slice151'))return
   const [name,ids,a,p,state,n]=list[b.dataset.slice151]
   $('spot').selectedIndex=0;$('part').value=n;preset()
   for(const id of ids)sel.add(id)
   off.clear();for(const j of sel)if(!ids.includes(j))off.add(j)
   const [x,y,z,d]={'6-0':[4,[152,155,154,153,152,151,157,157][n],0,12],'5-0':[2.6,p,1,7],'12-1':[26,p,3,6],'20-0':[7,p,4,11],'23-0':[6,p,-6,7]}[key]
   center=[x*+$('side').value,y,z];center[a]=p;size=d;focus();refresh();tab([2,1,3][a]);$('pos').value=p;draw()
   $('guide').textContent=ver+' · '+name+' ｜ '+state+' · '+'XYZ'[a]+' = '+p
   $('risk').textContent=hint;box.scrollTop=0
  }
  checks.showModal();checks.scrollTop=0
 }
 function summary144(){
  const available=key151() in warning152
  $('swap152').hidden=trial<16||!available||$('spot').selectedIndex>0||!!pair10.value
  $('swap152').textContent=trial===17?'回到共用版':'試看 V15.2'
  $('live151').textContent=trial===17?'V15.2 複核':'V15.1 通道複核'
  if(trial===17&&available)$('risk').textContent=warning152[key151()]

  $('live151').hidden=trial<16||!live151()||$('spot').selectedIndex>0||!!pair10.value
  const rr=relevant(study.results),paths=relevant(study.routes)
  const warn=rr.some(q=>q[9]!=='方向符合')||paths.some(q=>!q[8])
  checkBtn.textContent=(warn?'待查 · ':'')+'方向與路徑 '+(rr.length+paths.length)
  if(reviews[reviewKey()])checkBtn.textContent='分段複核 · 方向與路徑'
  if(trial>=16)checkBtn.textContent='歷史對照 · '+checkBtn.textContent
  checkBtn.classList.toggle('warn144',warn)
  checkBtn.disabled=!rr.length&&!paths.length
  if(checkBtn.disabled)checkBtn.textContent='待人工核對'
  box.querySelector('#cases144').innerHTML=study.links[$('region').value][+$('topic').value].split(' ').filter(Boolean).map(k=>'<button data-case144="'+k+'">方位參考 · '+pages[k].title+'</button>').join('')
 }
 checkBtn.onclick=()=>{
  const rr=relevant(study.results),paths=relevant(study.routes)
  const series=use146()?[[ '肱骨與旋肱後動、靜脈',+$('side').value===1?[90,2245,2410,1412]:[91,2242,2406,opposite.get(1412)],0,17,[16,15,14,13,12,11,10,9,8,6].includes(trial)?'試調 · 骨面相交已移除':'骨面相交 · 待查',0],...reviews[reviewKey()]]:reviews[reviewKey()]||[]
  const intro=(trial>=16?'<p>下列歷史數據未依共用版重算，僅供對照。</p>':trial===15?'<p>V14.20 局部試調，歷史紀錄沿用 V12。</p>':trial===14?'<p>V14.14 局部試調。歷史紀錄沿用 V12。</p>':trial===13?'<p>V14.13 聯合試調。歷史紀錄沿用 V12。</p>':trial===12?'<p>V14.12 局部路徑試調。歷史紀錄沿用 V12。</p>':trial===11?'<p>V14.11 試調。歷史紀錄沿用 V12。</p>':trial===10?'<p>V14.10 局部推估。下列歷史紀錄沿用 V12。</p>':trial===9?'<p>V14.9 局部試調。歷史分段及初篩沿用 V12。</p>':trial===8?'<p>V14.8 肩部與神經整合試調。下列歷史分段及初篩沿用 V12。</p>':[15,14,13,12,11,10,9,8,7].includes(trial)?'<p>以下為 V12 基準紀錄。試調後的相交變化請看接觸對照。</p>':[15,14,13,12,11,10,9,8,6].includes(trial)?'<p>血管試調僅更新肱骨切面及相交紀錄。其餘分段及初篩列出 V12 基準資料。</p>':'')+(series.length?'<h3>分段複核 · V14.5</h3><p>'+notes[reviewKey().split('-').slice(0,2).join('-')]+' 數字為圖譜座標或取樣次數。點選查看相關組織。</p>'+series.map(([label,ids,a,x,result],i)=>'<button data-step145="'+i+'"><b>'+label+'</b><small>'+result+'</small></button>').join('')+'<a href="./review145.csv" download>下載分段紀錄 ↓</a><hr><h3>V14.4 初篩紀錄</h3><p>舊參照面與單片測試保留供比較。待查不代表斷裂或錯位。</p>':'')
  checks.innerHTML='<header><b>'+topic()[0]+' · '+(+$('region').value===16?'全腹':$('side').selectedOptions[0].text)+' </b><button id="back144">關閉 ×</button></header><p>'+ $('version').textContent+' · 按一項回到模型。按「還原」恢復主題。</p>'+intro+'<h3>典型關係與單一切面</h3>'+
   rr.map((q,i)=>'<button data-cut144="'+i+'">'+q[8]+'<small>'+['矢狀','橫切','冠狀'][q[4]]+' · '+q[9]+'</small></button>').join('')+
   '<p>比較截面中心的方向，腕部另在相同位置比較深淺。缺少邊界、彎曲或多分支可能影響結果。仍需核對完整通道。</p>'+
   (paths.length?'<h3>兩個參照面間的網格</h3>'+paths.map((q,i)=>'<button data-path144="'+i+'">'+items[q[4]].label+'<small>'+(q[8]?'同一片跨越':'未見同片跨越 · 待查')+'</small></button>').join('')+'<p>跨越只表示同一連通片延伸至兩個參照面，不保證走行與接續正確。</p>':'')+
   '<a href="./directions144.csv" download>方向紀錄 ↓</a>　<a href="./routes144.csv" download>路徑紀錄 ↓</a>'
  checks.onclick=e=>{
   const b=e.target.closest('button');if(!b)return
   checks.close();if(b.id==='back144')return
   const step=series[b.dataset.step145]
   if(step){
    const [label,ids,a,p,result,n]=step
    $('part').value=n;preset();off.clear()
    for(const j of sel)if(!ids.includes(j))off.add(j)
    const key=reviewKey().split('-').slice(0,2).join('-')
    const [x,y,z,d]={'6-0':[4,[153,155,154,153,152,151][n],0,9],'6-1':[6,149,1,10],'5-0':[3,p,1,7],'7-0':[p,146,-5,9],'8-1':[p,144,-3,10],'20-0':[6,p,4,9],'12-1':[26,p,3,7]}[key]
    center=[Math.abs(x)*+$('side').value,y,z];size=d;focus()
    refresh();tab([2,1,3][a]);$('pos').value=p;draw()
    $('guide').textContent='指定切面 '+ 'XYZ'[a]+' = '+p+' · '+label+' ｜ '+result
    box.scrollTop=0;return
   }
   $('part').value=0;preset()
   const q=rr[b.dataset.cut144],path=paths[b.dataset.path144]
   off.clear()
   for(const j of sel)if(q?![q[6],q[7]].includes(j):path[4]!==j)off.add(j)
   refresh()
   if(q){tab([2,1,3][q[4]]);$('pos').value=q[5];draw()}
   else {tab(renderer?0:1);focus();draw()}
   box.scrollTop=0
  }
  checks.showModal();checks.scrollTop=0
 }
 const spots=[
  [22,4.8059,43.2882,-4.1794,[1493,66],[1487,67]],
  [23,6.5529,7.0088,-5.5147,[2289,58,1538,2465,1299],[2287,59,1531,2462,1300]],
  [23,7.1294,9.6647,-5.5882,[2289,66,1538,2465],[2287,67,1531,2462]],
  [14,2.3,133.01,10.5059,[2166,2319,228,2566,1295,2826],[2169,2321,228,2828,1296,2829]],
  [14,1.3529,134.3412,9.9824,[1481,228],[1480,228]],
  [14,10.7941,127.4853,8.8618,[1481,224,1969,2326],[1480,225,1970,2327]],
  [5,2.3,152.5,.6,[1376,1967,2359,740],[1375,1964,2358,741]],
  [12,25.6,90.8,2.8,[1455,1475,1325,1461],[1453,1469,1326,1457]],
  [20,7,86.4,4.5,[1502,1499,1493,1494,2307,2481],[1500,1498,1487,1488,2305,2478]],
  [14,13.6,133.5,-3,[2326,1969,1481,224],[2327,1970,1480,225]],
  [13,26.45,88.29,2.68,[2213,2400,88,525,553,1142,1154,1158,1248],[2212,2399,89,526,554,1143,1155,1159,1249]]
 ]
 const levels13=[0,1,2,4,5,6,7,8]
 for(const c of levels13){
  const b=[226,218,214,224,222,204,210,212,206][c]
  spots.push([14,0,0,-3,[2326,1969,1481,b],[2327,1970,1480,b+1]])
  $('spot').add(new Option('推定第 '+(c+3)+' 肋後外側 · 片段 '+c))
 }
 const extra14=[
 ['淺掌動脈弓與第五掌骨',13,26.1,86.65,3.1,[2232,82,1142,1154,2227],[2229,83,1143,1155,2225],'兩側第五掌骨相交未再檢出，仍需核對指動脈接續。'],
 ['深掌動脈弓與鉤骨',13,26.45,88.29,2.68,[2213,88,525,553,1142],[2212,89,526,554,1143],'弓與鉤骨仍相交。'],
 ['淺掌靜脈弓與第四掌骨',13,26.92,86.58,2.3,[2395,86,1248,1142],[2393,87,1249,1143],'仍需核對靜脈與屈肌腱鞘的層次。'],
 ['深掌靜脈弓與第五掌骨',13,26.09,87.41,2.61,[2400,82,553,1142],[2399,83,554,1143],'兩側骨內點減少，仍有相交。'],
 ['胸骨後緣與胸橫肌',14,1.68,133.5,9.8,[228,1295,2166,2319],[228,1296,2169,2321],'兩側胸橫肌與胸骨網格重疊。此為舊版紀錄。'],
 ['額底外側動脈與顳肌',1,5.5,170.44,4.18,[2129,798,154,141,1702,2863],[2122,799,155,141,1701,2863],'左側與顳肌相交未再檢出，仍與顱骨相交。右側僅供比較。'],
 ['尺神經淺支與深支',12,26.18,89.42,3.4,[1463,1455,1461,1475,1152],[1459,1453,1457,1469,1153],'模型淺支與深支相交，深支與主幹未檢出直接面接觸。分叉點待核。'],
 ['股神經與隱神經',20,7,90.67,4.35,[1502,1493,1499,1012,1014,2307],[1500,1487,1498,1013,1015,2305],'隱神經與主幹表面有接觸。仍需核對分支走向。']
 ]
 for(const [name,...entry] of extra14){spots.push(entry);$('spot').add(new Option(name))}
 const checks15=[
 ['肋間主束候選',14,13.6,133.37,-3.05,[1481,1969,2326,224,222,1277,1275],[1480,1970,2327,225,223,1278,1276],'第六肋下緣附近。觀察神經與內、最內肋間肌的界面。',3],
 ['第十肋間 · 側支待辨',14,12.77,116.3,-3.05,[1481,1969,2326,212,206,1277,1275],[1480,1970,2327,213,207,1278,1276],'靠近第十一肋上緣。未見獨立分叉證據，保留主束偏移的可能。',3],
 ['淺掌弓 · 屈肌腱',13,25.925,86.04,3.2,[2232,2395,1142,1154,1158,82],[2229,2393,1143,1155,1159,83],'典型淺掌動脈弓在屈肌腱掌側。核對此處是否偏深。',2],
 ['深掌弓 · 掌側韌帶',13,27.225,87.853,2.73,[2213,2400,553,505,1142,1154,1158,86],[2212,2399,554,506,1143,1155,1159,87],'此處深掌動脈弓中心位於指屈肌深面、掌側腕掌韌帶淺面。滑動切面核對兩端。',2],
 ['胸橫肌 · 肋軟骨附著區',14,3.2,135,9.5,[1295,228,241,249,237,233,245,243],[1296,228,242,250,238,234,246,244],'第 2 至 6 肋軟骨與肌肉有面交。請旋轉觀察，面交無法證明附著正確。',0],
 ['胸骨後 · 動靜脈通道',14,1.68,133.513,10.06,[2166,2319,228,1295],[2169,2321,228,1296],'胸骨後緣與胸橫肌前緣過近，動脈截面前後跨度超出間隙。',1],
 ['額骨內板 · 前額動脈',1,6.08,172.457,3.93,[2128,141,154,1702],[2121,141,155,1701],'三向射線均發現骨板範圍內的頂點。請連續查看額骨、頂骨交界。',1],
 ['尺神經 · 主幹標記終點',12,24.9,92.94,2,[1463,1455,1461,1152],[1459,1453,1457,1153],'主幹與淺支的標記交界較近端。比較下一個切面。',1],
 ['尺神經 · 深淺支交會',12,26.19,89.39,3.38,[1455,1461,525,88,1152],[1453,1457,526,89,1153],'深支在此附近接觸標為淺支的網格。近端共幹的標記仍待核。',1],
 ['迷走神經 · 偏內段',5,2.3,154.513,0.4,[1376,1967,2359,740],[1375,1964,2358,741],'神經截面中心在兩血管中心的內側。請與下一切面對照。',1],
 ['迷走神經 · 血管後方',5,2.3,152.513,0.4,[1376,1967,2359,740],[1375,1964,2358,741],'神經中心位在動靜脈中心之間且偏後，不能據此確認全段都在鞘內。',1],
 ['股神經 · 股三角',20,5.7,91.013,4.5,[1502,2307,2481,1012,1014,1493,1499],[1500,2305,2478,1013,1015,1487,1498],'由外向內比較神經、動脈、靜脈。中心順序符合仍須檢查分支與肌肉。',1]
 ]
 const first15=spots.length+1
 for(const [name,...entry] of checks15){spots.push(entry);$('spot').add(new Option('V14.15 · '+name))}
 function showSpot(){
  const n=$('spot').selectedIndex,s=+$('side').value
  const [,x,y,z,left,right]=spots[n-1],ids=s===1?left:right
  const c=n===10?3:levels13[n-12],r=c==null?null:thirteen.bundles[c+(s===1?0:9)]
  center=r?[s*r[0],r[1],z]:[s*x,y,z];size=r?4.6:n>=20?5:n===11?5:8;sel.clear();off.clear()
  ids.forEach(i=>sel.add(i))
  $('guide').textContent=$('spot').value+' · 使用上方按鈕對照試調版本。'
  $('risk').textContent=['','兩版均已試調隱神經。','V14.9 避開距骨。同步調整脛神經與足底分支，仍待複核。','V14.9 避開脛骨。仍須核對內踝後方各肌腱。','胸骨旁仍有相交。搭配胸橫肌及肺葉檢查。','此處未調整，仍有骨內訊號。','從上至下觀察靜脈、動脈與神經。後外側另見逐組複查。','比較動靜脈後方的迷走神經，鞘內位置未確認。','淺支往掌側試移，支持帶深淺仍待查。','神經應偏股動脈外側，另有遠端相交。','典型由上至下為靜脈、動脈、神經。V14.12 請對照上方肋間排列取樣。中心順序符合仍可能重疊。','弓與鉤骨仍重疊。對照屈肌腱與掌側韌帶，未見同切面不代表缺失。'][n]
  if(r){
   const [total,between,inMuscle,other,unknown]=fourteen.ribs[c+(s===1?0:9)]
   for(const j of s===1?[1273,1277,1275]:[1274,1278,1276])sel.add(j)
   $('risk').textContent='推定第 '+(c+3)+' 肋，側支未辨識。主束候選 '+total+' 面，內與最內層間 '+between+'，肌內投影 '+inMuscle+'，其他 '+other+'，邊界不足 '+unknown+'。'
  }
  if(n>=20)$('risk').textContent=spots[n-1][6]
  $('audit').dataset.v13=ids[0];$('audit').textContent=items[ids[0]].label+' · 驗收'
  if(n>=first15){
   size=[5,5,4,4,15,5,5,4,4,6,6,9][n-first15]
   $('guide').textContent=$('spot').value+' ｜ 說明依 V14.14 幾何取樣，尚待解剖複核。'
  }
  focus();refresh();tab(n>=first15?spots[n-1][7]:r?3:n===6?2:1);box.scrollTop=0
 }
 function preset(){
  clear10()
  if(regionalView&&$('spot').selectedIndex>0)return showSpot()
  if(regionalView){
   const [, [x,y,z,d],ids,guide,risk]=topic(),side=+$('side').value
   center=[x*side,y,z];size=d;sel.clear();off.clear()
   for(const id of ids)sel.add(side===1||!items[id].side?id:opposite.get(id))
   if(key151()==='12-1')sel.add(side===1?2231:2228)
   if(plan147())for(const id of plan147()[0])sel.add(side===1?id:opposite.get(id))
   if(use146())sel.add(side===1?2410:2406)
   if(+$('region').value===6&&+$('topic').value===0&&+$('part').value>5){
    sel.clear()
    for(const id of [1401,742,254,900,2318,1875])sel.add(side===1||!items[id].side?id:opposite.get(id))
    center=[side*2.98,156.8,-1];size=5.2
   }
   $('guide').textContent=guide;$('risk').textContent=risk
   const target=[...sel][0]
   $('audit').dataset.v13=target
   $('audit').textContent=items[target].label+' · 驗收'
   $('chosen').scrollTop=0
   focus();refresh();tab(mode);return
  }
  const i=+$('area').value,[name,x,y,z,d,re]=areas[i],s=+$('side').value
  center=[s*x,y,z];size=d;sel.clear();off.clear()
  items.forEach((m,j)=>{if((!m.side||m.side===s)&&re?.test(m.name))sel.add(j)})
  leaveRoute();$('follow').value=0;message()
  relations=regional[i].filter(([side])=>!side||side===s)
  if(!re)for(const [,a,b] of relations){sel.add(a);sel.add(b)}
  $('rel').innerHTML=opts(['配對比較 · '+relations.length+' 組',...relations.map(([,a,b])=>items[a].label+' × '+items[b].label)])
  $('metric').textContent=''
  focus();refresh();tab(mode)
 }
 function find(){
  const q=$('search').value.trim().toLowerCase(),g=+$('group').value
  $('found').replaceChildren()
  items.forEach((m,j)=>{if((!regionalView||!m.side||m.side===+$('side').value)&&(g<0||g===m.sys)&&m.key.includes(q))$('found').add(new Option(j+' '+m.label,j))})
 }
 $('search').oninput=$('group').onchange=find
 $('add').onclick=()=>{if(!$('found').value)return;let j=+$('found').value;sel.add(j);off.delete(j);refresh()
 if(sel.size===1){const b=new T.Box3().setFromArray(items[j].v);center=b.getCenter(new T.Vector3()).toArray();size=Math.max(2,...b.getSize(new T.Vector3()).toArray())*1.2;focus();tab(mode)}}
 $('pair').onchange=()=>{point=pairs[+$('pair').value-1];if(!point){preset();return}center=point.slice(2);size=8;focus();tab(mode)}
 $('area').onchange=preset;$('reset').onclick=()=>{$('part').value=0;preset()}
 $('side').onchange=()=>{if(regionalView){
   if(pair10.value){
    const [,b,i]=next10.spots[+pair10.value]
    const mate=next10.spots.findIndex(([,bone,id,x])=>Math.sign(x)===+$('side').value&&(bone===b||opposite.get(b)===bone||opposite.get(bone)===b)&&(opposite.get(i)===id||opposite.get(id)===i))
    if(mate>=0){pair10.value=mate;pair10.onchange();return}
   }
   clear10();find();preset();return}if(site){loadSite(+$('site').value,trial);return}if(+$('stage').value){const k=$('stage').value;preset();$('stage').value=k;stage()}else preset()}
 $('empty').onclick=()=>{leaveRoute();message();sel.clear();off.clear();refresh()}
 $('quit').onclick=()=>box.close()
 $('center').onclick=()=>{if(regionalView&&+$('region').value===6&&+$('topic').value===0&&+$('part').value){$('target').click();return}if(site){zoomSeam();return}if(active){locate();return}const [x,y,z,d]=regionalView?topic()[1]:areas[+$('area').value].slice(1);center=[x*+$('side').value,y,z];size=d;point=null;$('pair').value=0;focus();tab(mode)}
 $('dots').onchange=$('fade').onchange=()=>{rebuild();draw()}
 $('pos').oninput=()=>{ruler=[];draw()}
 Array.from($('tabs').children).forEach((b,i)=>b.onclick=()=>tab(i))
 canvas.onclick=e=>{
  if(ruler.length===2)ruler=[]
  ruler.push([e.offsetX,e.offsetY]);draw()
 }
 canvas.onwheel=e=>{ruler=[];e.preventDefault();size=T.MathUtils.clamp(size*Math.exp(e.deltaY*.001),.8,225);draw()}
 new ResizeObserver(draw).observe(plot)
 $('part').onchange=preset
 $('target').onclick=()=>{
  const i=+$('side').value===1?1401:1400
  sel.add(i);off.delete(i);refresh()
  const a=new T.Box3(),m=items[i],p=new T.Vector3()
  for(const j of m.f)a.expandByPoint(p.fromArray(m.v,j*3))
  center=a.getCenter(p).toArray();size=Math.max(...a.getSize(p).toArray())*1.75
  focus();tab(mode)
 }
 $('model').add(new Option('V14.6 旋肱後血管 · 推估','6'))
 $('model').add(new Option('V14.7 神經與分支 · 推估','7'))
 $('model').add(new Option('V14.8 整合試調','8'))
 $('model').add(new Option('V14.9 局部試調 · 待複核','9'))
 $('model').add(new Option('V14.10 局部試調 · 待複核','10'))
 $('model').add(new Option('V14.11 局部試調 · 待複核','11'))
 $('model').add(new Option('V14.12 局部路徑試調 · 待複核','12'))
 $('model').add(new Option('V14.13 多組織聯合試調 · 待複核','13'))
 $('model').add(new Option('V14.14 肌層及分支複核','14'))
 $('model').add(new Option('V14.20 五區批次試調 · 待複核','15'))
 $('model').add(new Option('V15 共用版 · 指定骨面初篩','16'))
 $('model').add(new Option('V15.2 臂叢與跗骨隧道 · 試調','17'))
 $('batch20').onclick=()=>{$('model').value=trial===15?14:15;compare(+$('model').value)}
 $('try14').onclick=()=>{$('model').value=trial===14?13:14;compare(+$('model').value)}
 $('try13').onclick=()=>{$('model').value=trial===13?12:13;compare(+$('model').value)}
 $('try12').onclick=()=>{$('model').value=trial===12?11:12;compare(+$('model').value)}
 $('try11').onclick=()=>{$('model').value=trial===11?10:11;compare(+$('model').value)}
 $('try10').onclick=()=>{$('model').value=trial===10?9:10;compare(+$('model').value)}
 const pair10=$('pair10'),detail10=$('detail10')
 const clear10=()=>{pair10.value='';detail10.textContent=''}
 const region10={'肋':14,'胸':14,'掌':13,'顱':1,'腓':22,'足':24}
 let chapter
 next10.spots.forEach(([group,b,i,x],k)=>{
  if(chapter?.label!==group){chapter=document.createElement('optgroup');chapter.label=group;pair10.append(chapter)}
  chapter.append(new Option((fourteen.stats[k][2]?'待查 ':thirteen.stats[k][2]?'本輪未檢出 ':'')+(k+1)+' · '+items[b].label+' ／ '+items[i].label,k))
 })
 pair10.onchange=()=>{
  if(!pair10.value){clear10();preset();return}
  const k=+pair10.value,[g,b,i,x,y,z,old,now,status]=next10.spots[k]
  const s=x>0?1:-1
  $('side').value=s;$('region').value=region10[g[0]];$('model').value=15;$('region').onchange(0)
  pair10.value=k;sel.clear();off.clear()
  const ids=[i,b]
  if(g.startsWith('肋'))ids.push(...(s===1?[1481,1969,2326]:[1480,1970,2327]))
  if(b===228)ids.push(...(s===1?[2166,2319,1295,2826,2566]:[2169,2321,1296,2828,2829]))
  if(g.startsWith('掌'))ids.push(...(s===1?[2213,2232,2400,525,553,1142,1154]:[2212,2229,2399,526,554,1143,1155]))
  if(g.startsWith('顱'))ids.push(...(i===2129?[1702,1812,2110,2138]:s===1?[1716,1732,2132,2110]:[1717,1733,2125,2109]))
  for(const id of ids)sel.add(id)
  center=[x,y,z];size=b===228?9:g.startsWith('肋')?6:4
  const [pre,post,,result]=fourteen.stats[k];detail10.textContent='V14.13 → V14.14 骨內頂點 '+pre+' → '+post+' ｜ '+result+'（試調）'
  $('guide').textContent=items[b].label+' ／ '+items[i].label+' · 定位在 V14.9 取樣點。'
  const note= b===224||b===225?'請另選第六肋後外側切面，檢查主束排序與邊緣。':b===228?'兩側胸廓內動脈均仍與胸骨、胸橫肌及肺上葉相交。':g.startsWith('掌')?'須另核對掌弓、屈肌腱及韌帶深淺。':g.startsWith('顱')?'須核對動脈分支與顱骨內板，不能由網格確認分支名稱。':'未再檢出仍須核對整段路徑。'
  $('risk').textContent=note+' 下方相交數含其他組織。'
  $('audit').dataset.v13=i;$('audit').textContent=items[i].label+' · 驗收'
  focus();refresh();tab(g.startsWith('肋')?3:1);box.scrollTop=0
 }
 $('new149').onclick=()=>{$('model').value=trial===9?8:9;compare(+$('model').value)}
 $('merge').onclick=()=>{$('model').value=trial===8?4:8;compare(+$('model').value)}
 $('spot').onchange=()=>{
  const n=$('spot').selectedIndex
  clear10()
  if(!n){preset();return}
  $('region').value=spots[n-1][0];$('model').value=n>=first15||trial===15?15:14
  $('region').onchange(0);$('spot').selectedIndex=n;showSpot()
 }
 $('swap').onclick=()=>{$('model').value=[15,14,13,12,11,10,9,8,7].includes(trial)?4:7;$('model').onchange()}
 $('cross').onclick=()=>{
  $('spot').selectedIndex=0;const [ids,y,x,z,d]=plan147(),sign=+$('side').value
  preset();off.clear()
  const keep=ids.map(i=>sign===1?i:opposite.get(i))
  for(const id of sel)if(!keep.includes(id))off.add(id)
  center=[x*sign,y,z];size=d;focus();refresh();tab(1);box.scrollTop=0
 }
 const sync146=()=>{
  $('model').options[4].disabled=!plan147()
  if(!plan147()&&+$('model').value===7){$('model').value=4;compare(4)}
  $('model').options[3].disabled=!use146()
  if(!use146()&&+$('model').value===6){$('model').value=4;compare(4)}
 }
 $('switch').onclick=()=>{$('model').value=[15,14,13,12,11,10,9,8,6].includes(trial)?4:6;$('model').onchange()}
 $('bonecut').onclick=()=>{checkBtn.click();checks.querySelector('[data-step145]').click()}
 $('topic').onchange=()=>{clear10();$('spot').selectedIndex=0;sync146();$('part').value=0;preset()}
 $('region').onchange=(t=0)=>{clear10();
  $('spot').selectedIndex=0
  const r=+$('region').value
  $('part').value=0
  $('topic').innerHTML=opts(regionModules.get(r).topics.map(t=>t[0]))
  $('topic').value=typeof t==='number'?t:0
  sync146();$('model').options[2].disabled=r!==6
  if(r!==6&&trial===5){$('model').value=4;trial=4}
  preset();compare(+$('model').value)
 }
 $('model').onchange=()=>{if(!pair10.value&&!$('spot').selectedIndex)$('guide').textContent=topic()[3];compare(+$('model').value)}
 enter=local=>{
  if(requestedSide)$('side').value=requestedSide
  $('model').value=originalMode?0:16
  $('spot').selectedIndex=0;clear10();$('part').value=0
  regionalView=local
  box.classList.toggle('local14',local)
  $('title').textContent=local?'局部觀察 · V15.2':'結構驗證'
  $('quit').textContent=local?'返回 ×':'返回索引 ×'
  ;(local?$('sideSlot'):sideHome).append($('side'))
  leaveRoute();$('follow').value=0;$('area').value=0;$('search').value='';$('group').value=-1
  $('dots').checked=!local;$('fade').checked=true
  mode=renderer?0:2
  sync146();trial=local?+$('model').value:0;find();preset();compare(trial)
  if(local&&destination){const [r,t]=destination.split('-');$('region').value=r;$('region').onchange(+t);destination=null}
  box.scrollTop=box.querySelector('aside').scrollTop=0
 }
 enter(wanted)
}
