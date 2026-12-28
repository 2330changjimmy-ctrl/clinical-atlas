import {filterLayers,paths} from './chains'
import {createGPU,trace} from './renderer'
import {loadLayers} from './layers'
import mesh from './mesh.json'
export const joints=mesh.j
const v=Float32Array.from(mesh.v,x=>x/1000), n=Float32Array.from(mesh.n,x=>x/1000)
const num=mesh.a.length
const X=new Float32Array(Math.max(num,110000)),Y=X.slice(),Z=X.slice(),R=X.slice(),G=X.slice(),B=X.slice()
const b=Uint16Array.from(mesh.b), ao=mesh.a
const {min,max,floor,ceil,abs,cos,sin}=Math
// Map interaction points only. All anatomy vertices stay in one atlas frame.
function interp(y,ys,values){
 let i=1
 while(i<ys.length-1&&y>ys[i])i++
 const t=max(0,min(1,(y-ys[i-1])/(ys[i]-ys[i-1])))
 return values[i-1]*(1-t)+values[i]*t
}
function indexPoint(point){
 const [x,y,z]=point.map(c=>c*171.05/180),u=abs(x)
 const edge=interp(y,[0,60,85,113,142,147],[23,20,17,15,13,19])
 const a=max(0,min(1,(u-edge)/6)),leg=max(0,min(1,(90-y)/22))*(1-a)
 const torso=interp(y,[0,7,44,84,104,131,141,151,171],[0,7,53,94,111,135,145,158,180])
 const arm=interp(y,[65,78,86,110,140,171],[67,81,92,119,144,180])
 const dx=min(u/5,1)*leg*interp(y,[0,45,70],[6.3,4.1,2.3])+a*interp(y,[65,78,86,110,132,144],[12,11,10,6.6,3,0])
 const dz=interp(y,[0,45,84,110,140,160],[6.4,5.6,2,1,3,6])+a*interp(y,[65,86,110,140],[-2,-.5,2.8,1])
 return [x*interp(y,[0,55,85,140,155],[1.08,1.08,1.09,1.13,1.09])+Math.sign(x)*dx,torso+(arm-torso)*a,z*1.07+dz]
}
function atlasPoint(p){
 let q=p.slice()
 for(let i=0;i<20;i++){
  const r=indexPoint(q)
  for(let j=0;j<3;j++)q[j]+=(p[j]-r[j])*(j===0?.35:.7)
 }
 return q
}
export function init(canvas,overlay,onClick,onHover,onChange){
 const ctx=canvas.getContext('2d')
 let W,H,w,h,k,ratio,cx,cy,depth,frame,pixels,cA,sA,cB,sB,dirty=0,settle,anim,zoom=1,angle=0,tilt=0,center=[0,90,0],pan=false
 // Orthographic camera. Z increases toward the viewer.
 function basis(){
  cA=cos(angle);sA=sin(angle);cB=cos(tilt);sB=sin(tilt)
  k=Math.min(H*.00491,W*.0067)*zoom
  cx=W/2;cy=H*.492
 }
 function project([x,y,z]){
  x-=center[0];y-=center[1];z-=center[2]
  return [cx+k*(x*cA-z*sA),cy-k*(y*cB-(x*sA+z*cA)*sB)]
 }
 function unproject(x,y,d=0){
  let u=(x-cx)/k,t=(cy-y)/k,l=cB*d-sB*t
  return [center[0]+cA*u+sA*l,center[1]+cB*t+sB*d,center[2]-sA*u+cA*l]
 }
 let systems=[],anatomy,internal=false,touched,used=0,layerDepth,layerPixels
 let gpu,base,fine,requested=false,active=[],settings,visible=[],head,fragments
 function prepare(fast){
  const detailed=zoom>=1.65&&!fast
  if(detailed&&!requested){
   requested=true
   loadLayers(true).then(result=>{fine=result;if(systems.length)redraw()}).catch(()=>{document.querySelector('#quality').textContent='高細節載入失敗，使用標準版'})
  }
  anatomy=detailed&&fine?fine:base
  active=settings.filter(([,a])=>a>0)
  const output=document.querySelector('#quality')
  if(!output.textContent.includes('失敗'))output.textContent=anatomy===fine?'高細節':detailed?'細節載入中…':'標準細節'
  ;[anatomy,active]=filterLayers(anatomy,active)
  active=active.filter(([,a])=>a>0)
  if(gpu===undefined){
   try{gpu=createGPU(canvas,redraw)}catch{gpu=null}
  }
  if(gpu){
   try{return gpu.render({W,H,k,cx,cy,cA,sA,cB,sB,center,fast,active,data:anatomy})}
   catch(e){console.warn(e);gpu.el.remove();gpu=null}
  }
  return false
 }
 function cast(x,y,ids){
  return trace(unproject(x,y,350),[-sA*cB,-sB,-cA*cB],ids.map(id=>anatomy[id]))
 }
 function triangle(i,j,l){
  const x=X[i],y=Y[i],dx=X[j]-x,dy=Y[j]-y,ex=X[l]-x,ey=Y[l]-y,det=dx*ey-dy*ex
  if(internal?abs(det)<.00001:det>=-.001)return
  const x0=max(0,ceil(min(x,X[j],X[l]))),x1=min(w-1,floor(max(x,X[j],X[l]))),
        y0=max(0,ceil(min(y,Y[j],Y[l]))),y1=min(h-1,floor(max(y,Y[j],Y[l])))
  if(x0>x1||y0>y1)return
  const ax=ey/det,ay=-ex/det,bx=-dy/det,by=dx/det
  const edge1=1/Math.hypot(ax,ay),edge2=1/Math.hypot(bx,by)
  for(let py=y0;py<=y1;py++){
   let a=(x0-x)*ax+(py-y)*ay,bb=(x0-x)*bx+(py-y)*by,p=py*w+x0
   for(let px=x0;px<=x1;px++,p++,a+=ax,bb+=bx){
    if(a<-.00001||bb<-.00001||a+bb>1.00001)continue
    const c=1-a-bb,d=c*Z[i]+a*Z[j]+bb*Z[l]
    if(d<=depth[p])continue
    if(internal&&depth[p]<-999)touched[used++]=p
    const wire=internal?0:max(0,1-min(a*edge1,bb*edge2)/(.72*ratio))*min(1,min(edge1,edge2)/6)
    depth[p]=d
    let q=p*4
    pixels[q]=c*R[i]+a*R[j]+bb*R[l]+wire*24
    pixels[q+1]=c*G[i]+a*G[j]+bb*G[l]+wire*32
    pixels[q+2]=c*B[i]+a*B[j]+bb*B[l]+wire*33
    pixels[q+3]=255
   }
  }
 }
 function drawSystems(){
  if(!systems.length)return
  if(!layerDepth||layerDepth.length!==depth.length){
   layerDepth=new Float32Array(w*h).fill(-1e4)
   head=new Int32Array(w*h)
   touched=new Uint32Array(w*h)
   layerPixels=new Uint8ClampedArray(w*h*4)
  }
  const skinDepth=depth,output=pixels
  depth=layerDepth;pixels=layerPixels;internal=true
  head.fill(-1)
  fragments=[]
  let offset=0
  for(const [id,alpha] of active){
   used=0
   for(const {v,n,f,count,rgb} of anatomy[id]){
    let left=w,right=0,top=h,bottom=0
    for(let i=0;i<count;i++){
     const j=i*3,x=v[j]-center[0],y=v[j+1]-center[1],z=v[j+2]-center[2],l=x*sA+z*cA
     X[i]=(cx+k*(x*cA-z*sA))*ratio;Y[i]=(cy-k*(y*cB-l*sB))*ratio;Z[i]=l*cB+y*sB
     left=min(left,X[i]);right=max(right,X[i]);top=min(top,Y[i]);bottom=max(bottom,Y[i])
    }
    if(left>w||right<0||top>h||bottom<0)continue
    for(let i=0;i<count;i++){
     const j=i*3,u=n[j]*cA-n[j+2]*sA,m=n[j]*sA+n[j+2]*cA,t=n[j+1]*cB-m*sB,r=m*cB+n[j+1]*sB
     const light=.44+.63*max(0,.64*r-.42*u+.64*t)+.12*max(0,u)
     const spec=21*max(0,.88*r-.26*u+.39*t)**8
     R[i]=rgb[0]*light+spec;G[i]=rgb[1]*light+spec;B[i]=rgb[2]*light+spec
    }
    for(let j=0;j<f.length;j+=3)triangle(f[j],f[j+1],f[j+2])
   }
   // Sparse depth-sorted fragments for browsers without WebGL2.
   const group={next:new Int32Array(used),z:new Float32Array(used),colors:new Uint8Array(3*used),alpha,start:offset}
   fragments.push(group)
   for(let j=0;j<used;j++){
    const p=touched[j],q=p*4,d=depth[p]
    depth[p]=-1e4
    group.z[j]=d
    for(let m=0;m<3;m++)group.colors[3*j+m]=pixels[q+m]
    group.next[j]=head[p];head[p]=offset++
   }
  }
  const stack=[]
  for(let p=0;p<head.length;p++){
   if(head[p]<0)continue
   let idx=head[p],count=0
   for(let g=fragments.length-1;idx>=0;g--){
    const layer=fragments[g],j=idx-layer.start
    if(j<0)continue
    let pos=count++
    while(pos>0&&stack[pos-1].d<layer.z[j])pos--
    let item=stack[count-1]||{}
    for(let q=count-1;q>pos;q--)stack[q]=stack[q-1]
    item.d=layer.z[j];item.c=layer.colors;item.j=3*j;item.a=layer.alpha
    stack[pos]=item;idx=layer.next[j]
   }
   let a=0,r=0,g=0,b=0
   for(let i=0;i<count;i++){
    const t=stack[i],m=(1-a)*t.a
    r+=t.c[t.j]*m;g+=t.c[t.j+1]*m;b+=t.c[t.j+2]*m;a+=m
   }
   const q=4*p
   output[q]=r/a;output[q+1]=g/a;output[q+2]=b/a;output[q+3]=255*a
  }
  fragments=null
  depth=skinDepth;pixels=output;internal=false
 }
 function draw(fast){
  basis()
  if(!W||!H)return
  const accelerated=systems.length&&prepare(fast)
  if(gpu)gpu.el.hidden=!accelerated
  canvas.style.opacity=accelerated?'0':'1'
  canvas.dataset.engine=accelerated?'WebGL2':'Canvas'
  if(systems.length){visible=active.map(a=>a[0])}
  if(!accelerated){
  ratio=min(fast?1:2.2,Math.sqrt((fast?950000:systems.length?2250000:4700000)/(W*H)))
  const nw=Math.round(W*ratio),nh=Math.round(H*ratio)
  if(w!==nw||h!==nh){
   canvas.width=w=nw;canvas.height=h=nh
   depth=new Float32Array(w*h);frame=ctx.createImageData(w,h);pixels=frame.data
  }
  pixels.fill(0);depth.fill(-1e4)
  if(!systems.length){
  for(let i=0;i<num;i++){
   const j=3*i,x=v[j]-center[0],y=v[j+1]-center[1],z=v[j+2]-center[2],l=x*sA+z*cA
   X[i]=(cx+k*(x*cA-z*sA))*ratio;Y[i]=(cy-k*(y*cB-l*sB))*ratio;Z[i]=l*cB+y*sB
   const u=n[j]*cA-n[j+2]*sA,m=n[j]*sA+n[j+2]*cA,t=n[j+1]*cB-m*sB,r=max(0,m*cB+n[j+1]*sB)
   const occ=max(.13,1-ao[i]*.0039),light=max(0,.58*r-.49*u+.65*t),spec=max(0,.87*r-.29*u+.4*t)**16
   const rim=(1-r)**2,side=max(0,.83*u+.37*t-.4*r)**2
   R[i]=(12+65*light+59*spec+62*rim+12*side)*occ
   G[i]=(54+112*light+58*spec+135*rim+55*side)*occ
   B[i]=(104+110*light+46*spec+139*rim+72*side)*occ
  }
  for(let q=0;q<b.length;q+=4){
   triangle(b[q],b[q+1],b[q+3]);triangle(b[q+2],b[q+3],b[q+1])
  }
  // Light the silhouette and the edges between surfaces at different depths.
  for(let p=w;p<w*h-w;p++){
   let d=depth[p]
   if(d< -999)continue
   let t=d-min(depth[p-1],depth[p+1],depth[p-w],depth[p+w])
   if(t>2){let i=p*4;pixels[i]+=62;pixels[i+1]+=108;pixels[i+2]+=102}
  }
  }else drawSystems()
  ctx.putImageData(frame,0,0)
  }
  paths(project)
  overlay({W,H,k,project:systems.length?p=>project(atlasPoint(p)):project,zoom,angle,tilt,pan})
 }
 function redraw(){
  if(!dirty)dirty=requestAnimationFrame(()=>{dirty=0;draw(true)})
  clearTimeout(settle);settle=setTimeout(()=>draw(false),115)
 }
 function pick(x,y,forgiving=false){
  if(systems.length&&anatomy)return cast(x,y,[7])[0]?.point||(forgiving?cast(x,y,visible)[0]?.point:null)
  if(!depth)return
  let dist=1e5,pt,m=forgiving?Math.ceil(6*ratio):0
  for(let i=-m;i<=m;i++)for(let j=-m;j<=m;j++){
   let u=Math.round(x*ratio)+i,t=Math.round(y*ratio)+j
   if(u<0||u>=w||t<0||t>=h||i*i+j*j>=dist)continue
   let d=depth[t*w+u];if(d< -999)continue
   dist=i*i+j*j;pt=unproject(u/ratio,t/ratio,d)
  }
  return pt
 }
 function move(dx,dy){
  center=unproject(cx-dx,cy-dy)
 }
 function scale(f,x=cx,y=cy){
  // Keep the surface under the pointer at the orbit depth when zooming.
  let target=pick(x,y,true)
  if(target&&zoom<=1.01){
   const [dx,dy,dz]=target.map((v,i)=>v-center[i])
   center=unproject(cx,cy,(dx*sA+dz*cA)*cB+dy*sB)
  }
  let a=unproject(x,y)
  zoom=min(36,max(1,zoom*f));basis()
  if(zoom<=1)center=[0,90,0]
  else{let b=unproject(x,y);center=center.map((v,i)=>v+a[i]-b[i])}
 }
 function rotate(dx,dy){
  angle-=dx*.009;tilt=max(-1.568,min(1.568,tilt+dy*.009))
 }
 function view(a=0,z=1,c=[0,90,0],t=0,native=false){
  cancelAnimationFrame(anim)
  if(!native&&systems.length&&z>1)c=atlasPoint(c)
  let start=performance.now(),old=angle,d=a-old,da=Math.atan2(sin(d),cos(d)),oz=zoom,oc=center,ot=tilt
  function step(ms){
   let f=1-(1-min(1,(ms-start)/390))**3
   angle=old+da*f;zoom=oz+(z-oz)*f;tilt=ot+(t-ot)*f
   center=c.map((x,i)=>oc[i]+(x-oc[i])*f)
   redraw();if(f<1)anim=requestAnimationFrame(step)
  }
  anim=requestAnimationFrame(step)
 }
 const pointers=new Map()
 let down,drag=false
 function local(e){let r=canvas.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]}
 function pair(){
  const [[x,y],[u,t]]=[...pointers.values()]
  return [(x+u)/2,(y+t)/2,Math.hypot(x-u,y-t)]
 }
 canvas.onpointerdown=e=>{
  cancelAnimationFrame(anim);onChange();onHover()
  canvas.setPointerCapture(e.pointerId);down=local(e);pointers.set(e.pointerId,down);drag=pointers.size>1
 }
 canvas.onpointermove=e=>{
  let [x,y]=local(e)
  if(!pointers.has(e.pointerId)){
   if(e.pointerType=='touch')return
   let p=pick(x,y)
   canvas.style.cursor=pan?'move':p?'pointer':'grab';onHover(p&&systems.length?indexPoint(p):p,x,y);return
  }
  if(!drag&&Math.hypot(x-down[0],y-down[1])<4)return
  drag=true;canvas.style.cursor='grabbing'
  let before=pointers.size===2?pair():null,[px,py]=pointers.get(e.pointerId)
  pointers.set(e.pointerId,[x,y])
  if(before){
   let [u,t,d]=pair();scale(d/max(.1,before[2]),before[0],before[1]);move(u-before[0],t-before[1])
  }else if(pan||e.shiftKey||e.buttons===2)move(x-px,y-py)
  else rotate(x-px,y-py)
  redraw()
 }
 canvas.onpointerup=e=>{
  pointers.delete(e.pointerId);canvas.style.cursor='grab'
  if(!drag&&e.button===0){const [x,y]=local(e),hits=systems.length&&anatomy?cast(x,y,visible):[]
   const pt=pick(x,y,true)||hits[0]?.point
   if(pt)onClick(systems.length?indexPoint(pt):pt,hits)}
 }
 canvas.onpointercancel=e=>{drag=true;pointers.delete(e.pointerId)}
 canvas.onpointerleave=()=>onHover()
 canvas.oncontextmenu=e=>e.preventDefault()
 canvas.onwheel=e=>{e.preventDefault();cancelAnimationFrame(anim);onHover();scale(Math.exp(-max(-350,min(350,e.deltaY*(e.deltaMode?20:1)))*.002),...local(e));redraw()}
 canvas.onkeydown=e=>{
  const cmd={ArrowLeft:[-12,0],ArrowRight:[12,0],ArrowUp:[0,-12],ArrowDown:[0,12]}[e.key]
  if(cmd){e.preventDefault();if(pan)move(...cmd);else rotate(...cmd);redraw()}
 }
 new ResizeObserver(()=>{W=canvas.clientWidth;H=canvas.clientHeight;if(W&&H)draw(false)}).observe(canvas)
 return {view,layers:(ids,data,options)=>{if(!!systems.length!==!!ids.length&&zoom>1){
  cancelAnimationFrame(anim)
  center=ids.length?atlasPoint(center):indexPoint(center)
 }
 systems=ids;base=anatomy=data;settings=options;visible=options?.filter(([,a])=>a>0).map(([i])=>i)||[];redraw()},adjust:f=>{scale(f);redraw()},toggle:()=>{pan=!pan;redraw()},reset:()=>{pan=false;view()},refresh:()=>draw(false)}
}
