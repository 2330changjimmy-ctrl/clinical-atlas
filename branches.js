import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
const $=id=>document.getElementById(id),data=JSON.parse($('parts').textContent)
const views=[
['01　頸動脈竇支與舌咽神經',[3.7,158.4,0],7,'頸動脈竇支 舌咽神經 內頸動脈 外頸動脈 頸總動脈 內頸靜脈 莖突咽肌','舌咽神經與外頸動脈分離。綠色為推估的頸動脈竇支，末端距內頸動脈表面約 0.56 mm，尚未確認附著。'],
['02　臂神經叢三幹六股三束',[9.5,149,-1.7],16,'上幹 中幹 下幹 上幹前股 中幹前股 下幹前股 上幹後股 中幹後股 下幹後股 外側束 內側束 後束 腋動脈','上、中幹前股匯向外側束，下幹前股延續至內側束，三個後股匯向後束。每側 12 個交界中，1 個有閉合共邊，11 個僅確認表面相交。'],
['03　腋動脈與三束',[12.25,146,-1.25],8,'外側束 內側束 後束 腋動脈 腋靜脈 胸小肌 尺神經','選「上方」沿身體長軸觀察。以腋動脈為基準，六個水平截面都符合外側、內側及後方的方向。後束距離仍需複核。'],
['04　胸外側神經與正中神經',[13,145.8,-1],10,'胸外側神經 外側束 內側束 外側根 內側根 正中神經近段 正中神經遠段 正中神經 尺神經 後束 腋動脈 腋靜脈','胸外側神經保留原起點，在推估外側束起始處相交。正中神經兩根於腋動脈前外側匯合。內側束由原尺神經近段重新分段。'],
['05　坐骨神經與腓腸神經',[9.6,47,-7],42,'坐骨神經 脛神經 腓總神經 腓腸內側皮神經 腓腸交通支 腓腸神經','坐骨神經分叉保留 V12 接縫。腓腸內側皮神經與腓腸神經新增 12 邊閉環，交通支僅驗到相交。'],
['05a　腓腸神經接縫放大',[7.45,43.165,-9.52],1.6,'腓腸內側皮神經 腓腸神經','舊交界小於原模型量化精度。新接縫讓兩側網格共用同一圈座標。可開啟線框比較。'],
['05b　坐骨神經近端',[5,96,-5],19,'坐骨神經','原有兩片近端網格均與主體相交，尚無共邊。保留片段並以不同顏色顯示，避免將未知分支強制併合。']]
const colors={'頸動脈竇支':'#45f6ae','外側束':'#40dfcb','內側束':'#b69aff','後束':'#ffae55','外側根':'#64ffed','內側根':'#dec4ff','正中神經近段':'#fff398','正中神經遠段':'#fff398','內頸動脈':'#fe8072','外頸動脈':'#ef4f59','腓腸神經':'#4ce4ce','腓腸交通支':'#b99eff','胸外側神經':'#ff9abb','腓總神經':'#ef906c','脛神經':'#bda1ff','尺神經':'#87baef'}
let renderer=new T.WebGLRenderer({antialias:true}),scene=new T.Scene(),cam=new T.PerspectiveCamera(34,1,.002,360)
$('view').prepend(renderer.domElement);renderer.setClearColor(0x101e30);renderer.setPixelRatio(Math.min(devicePixelRatio,2))
const ctrl=new OrbitControls(cam,renderer.domElement),light=new T.DirectionalLight(0xffffff,2)
light.position.set(3,6,5);cam.add(light);scene.add(cam,new T.HemisphereLight(0xffffff,0x7788aa,1.65))
const root=new T.Group();scene.add(root)
let v=1
function draw(){renderer.render(scene,cam)}
ctrl.addEventListener('change',draw)
function size(){const w=$('view').clientWidth,h=$('view').clientHeight;cam.aspect=w/h;cam.updateProjectionMatrix();renderer.setSize(w,h);draw()}
function load(reset=true){
 for(const m of root.children){m.geometry.dispose();m.material.dispose()}root.clear()
 const index=+$('pair').value,[name,center,d,keys,text]=views[index],side=$('side').value,s=side==='右'?-1:1
 $('desc').textContent=v?text:'V12 基準模型。未獨立標記的結構不顯示，切回試版可比較相同視角。'
 $('previous').classList.toggle('on',!v);$('current').classList.toggle('on',!!v)
 $('legend').replaceChildren()
 for(const k of keys.split(' ')){
  if(k==='正中神經'&&v)continue
  const part=data[side+v+k]||data[side+'0'+k]
  if(!part)continue
  const [x,f]=part,g=new T.BufferGeometry(),muted=/肌|靜脈/.test(k)
  const color=colors[k]||(/動脈/.test(k)?'#ff685d':/靜脈/.test(k)?'#549bff':/肌/.test(k)?'#d99d9d':/後股/.test(k)?'#ffb564':/前股/.test(k)?'#9fe4fa':'#ffda77')
  g.setAttribute('position',new T.Float32BufferAttribute(x,3));g.setIndex(f);g.computeVertexNormals()
  if(index===6){
   const parent=x.filter((_,i)=>i%3===0).map((_,i)=>i),find=i=>parent[i]===i?i:parent[i]=find(parent[i])
   for(let i=0;i<f.length;i+=3)for(let j=1;j<3;j++)parent[find(f[i+j])]=find(f[i])
   const counts={};parent.forEach((_,i)=>counts[find(i)]=(counts[find(i)]||0)+1)
   g.setAttribute('color',new T.Float32BufferAttribute(parent.flatMap((_,i)=>new T.Color(counts[find(i)]>100?color:counts[find(i)]>50?'#46e1cf':'#fc91ba').toArray()),3))
  }
  const m=new T.Mesh(g,new T.MeshStandardMaterial({color:index===6?'#ffffff':color,vertexColors:index===6,side:T.DoubleSide,wireframe:$('wire').checked,transparent:muted,opacity:muted?.26:1,depthWrite:!muted}));root.add(m)
  const b=document.createElement('button');b.style.color=color;b.textContent=k;b.onclick=()=>{m.visible=!m.visible;b.classList.toggle('off',!m.visible);draw()};$('legend').append(b)
 }
 if(reset){
 ctrl.target.set(center[0]*s,center[1],center[2]);const dir=$('angle').value
 const look=dir==='上方'?[0,1,.001]:dir==='前方'?[0,0,1]:dir==='後方'?[0,0,-1]:[.55*s,.15,index>=4?-1:1]
 cam.position.copy(ctrl.target).add(new T.Vector3(...look).normalize().multiplyScalar(d/Math.min(1,cam.aspect)));ctrl.update()}
 draw()
}
views.forEach((r,i)=>$('pair').add(new Option(r[0],i)))
for(const k of ['pair','side','angle'])$(k).onchange=()=>load()
$('wire').onchange=()=>load(false);$('previous').onclick=()=>{v=0;load(false)};$('current').onclick=()=>{v=1;load(false)};$('reset').onclick=()=>load()
size();load();new ResizeObserver(size).observe($('view'))
