import {WebGLRenderer,WebGLRenderTarget,DepthTexture,NearestFilter,OrthographicCamera,BufferGeometry,BufferAttribute,Mesh,DoubleSide,PlaneGeometry,ShaderMaterial,Vector3,Raycaster,MeshBasicMaterial} from 'three'

// A depth and colour tile per anatomical layer. Resolve visible surfaces
// per pixel, so swapping the selection order cannot change occlusion.
const surface={
 side:DoubleSide,
 vertexShader:`
 attribute vec3 tint;
 varying vec3 N,C;
 void main(){
   N=normalMatrix*normal;C=tint;
   gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
 }`,
 fragmentShader:`
 varying vec3 N,C;
 void main(){
   vec3 n=normalize(N);
   if(n.z<0.) n=-n;
   float key=max(0.,dot(n,normalize(vec3(-.5,.72,.7))));
   float fill=max(0.,dot(n,normalize(vec3(.72,.15,.65))));
   float rim=pow(1.-abs(n.z),3.);
   float gloss=pow(max(0.,dot(n,normalize(vec3(-.22,.36,.92)))),22.);
   gl_FragColor=vec4(C*(.52+.41*key+.18*fill)+.06*gloss+.11*rim,1.);
 }`
}
const resolve={
 depthTest:false,depthWrite:false,
 vertexShader:'varying vec2 U; void main(){U=uv; gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`
 varying vec2 U;
 uniform sampler2D colors,depths;
 uniform int count;
 uniform vec2 grid;
 uniform float opacity[13];
 void main(){
   float z[13];vec4 rgba[13];int size=0;
   for(int i=0;i<13;i++){
     if(i>=count)break;
     vec2 tile=vec2(mod(float(i),grid.x),floor(float(i)/grid.x));
     vec2 pos=(U+tile)/grid;
     float d=texture2D(depths,pos).r;
     if(d>=1.)continue;
     vec4 c=vec4(texture2D(colors,pos).rgb,opacity[i]);
     int j=size;
     for(int k=0;k<13;k++){
       if(j==0)break;
       if(z[j-1]<=d)break;
       z[j]=z[j-1];rgba[j]=rgba[j-1];j--;
     }
     z[j]=d;rgba[j]=c;size++;
   }
   vec4 outColor=vec4(0.);
   for(int j=0;j<13;j++){
     if(j>=size)break;
     vec4 c=rgba[j];
     outColor+=(1.-outColor.a)*vec4(c.rgb*c.a,c.a);
   }
   gl_FragColor=outColor;
 }`
}
function batch(list,material){
 const n=list.reduce((s,m)=>s+m.count,0),idx=new Uint32Array(list.reduce((s,m)=>s+m.f.length,0))
 const v=new Float32Array(n*3),normal=v.slice(),rgb=new Uint8Array(v.length)
 let start=0,p=0
 for(const m of list){
  v.set(m.v,start*3);normal.set(m.n,start*3)
  for(let j=0;j<m.count;j++)rgb.set(m.rgb,(start+j)*3)
  for(let j=0;j<m.f.length;j++)idx[p++]=start+m.f[j]
  start+=m.count
 }
 const g=new BufferGeometry()
 g.setAttribute('position',new BufferAttribute(v,3))
 g.setAttribute('normal',new BufferAttribute(normal,3))
 g.setAttribute('tint',new BufferAttribute(rgb,3,true))
 g.setIndex(new BufferAttribute(idx,1))
 return new Mesh(g,material)
}
export function createGPU(host,redraw){
 const el=document.createElement('canvas')
 const gl=el.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:false})
 if(!gl)return null
 const renderer=new WebGLRenderer({canvas:el,context:gl,alpha:true})
 renderer.autoClear=false
 renderer.debug.onShaderError=()=>{throw Error('Shader compilation failed')}
 el.style.pointerEvents='none';el.setAttribute('aria-hidden','true');host.after(el)
 el.addEventListener('webglcontextlost',redraw)
 el.addEventListener('webglcontextrestored',redraw)
 const camera=new OrthographicCamera(-1,1,1,-1,1,700)
 const light=new ShaderMaterial(surface),cache=new WeakMap()
 const dynamic=new Map()
 const target=new WebGLRenderTarget(1,1,{minFilter:NearestFilter,magFilter:NearestFilter,depthTexture:new DepthTexture(1,1)})
 const uniforms={colors:{value:target.texture},depths:{value:target.depthTexture},count:{value:0},grid:{value:[1,1]},opacity:{value:new Float32Array(13)}}
 const quad=new Mesh(new PlaneGeometry(2,2),new ShaderMaterial({...resolve,uniforms}))
 quad.frustumCulled=false
 const limit=Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),gl.getParameter(gl.MAX_RENDERBUFFER_SIZE))
 function render({W,H,k,cx,cy,cA,sA,cB,sB,center,fast,active,data}){
  if(gl.isContextLost()||!active.length)return false
  const cols=Math.min(active.length,Math.ceil(Math.sqrt(active.length*H/W))),rows=Math.ceil(active.length/cols)
  const ratio=Math.min(fast?1:2.2,Math.sqrt((fast?1700000:9000000)/(cols*rows*W*H)),limit/(cols*W),limit/(rows*H))
  const w=Math.max(1,Math.floor(W*ratio)),h=Math.max(1,Math.floor(H*ratio))
  if(el.width!==w||el.height!==h)renderer.setSize(w,h,false)
  target.setSize(w*cols,h*rows)
  camera.left=-cx/k;camera.right=(W-cx)/k;camera.top=cy/k;camera.bottom=(cy-H)/k
  camera.position.set(...center).addScaledVector(new Vector3(sA*cB,sB,cA*cB),350)
  camera.up.set(-sA*sB,cB,-cA*sB)
  camera.lookAt(...center);camera.updateProjectionMatrix()
  renderer.setRenderTarget(target);renderer.clear()
  target.scissorTest=true
  active.forEach(([id,a],i)=>{
   const list=data[id]
   if((id===1||id===2||id===12)&&!cache.has(list)){
    const old=dynamic.get(id)
    if(old){cache.get(old)?.geometry.dispose();cache.delete(old)}
    dynamic.set(id,list)
   }
   if(!cache.has(list))cache.set(list,batch(list,light))
   target.viewport.set(i%cols*w,Math.floor(i/cols)*h,w,h)
   target.scissor.copy(target.viewport)
   renderer.setRenderTarget(target)
   renderer.render(cache.get(list),camera)
   uniforms.opacity.value[i]=a
  })
  target.scissorTest=false
  target.viewport.set(0,0,w*cols,h*rows)
  uniforms.grid.value=[cols,rows];uniforms.count.value=active.length
  renderer.setRenderTarget(null);renderer.render(quad,camera)
  return true
 }
 return {el,render}
}

const ray=new Raycaster(),mat=new MeshBasicMaterial({side:DoubleSide})
export function trace(origin,direction,groups){
 ray.set(new Vector3(...origin),new Vector3(...direction))
 const hits=[]
 for(const group of groups)for(const m of group){
  if(!m.object){
   const g=new BufferGeometry()
   g.setAttribute('position',new BufferAttribute(m.v,3));g.setIndex(new BufferAttribute(m.f,1))
   g.computeBoundingSphere();g.computeBoundingBox()
   m.object=new Mesh(g,mat)
  }
  const geo=m.object.geometry
  if(!ray.ray.intersectsBox(geo.boundingBox))continue
  const result=ray.intersectObject(m.object,false)
  if(result.length)hits.push({mesh:m,d:result[0].distance,point:result[0].point.toArray()})
 }
 return hits.sort((a,b)=>a.d-b.d)
}
