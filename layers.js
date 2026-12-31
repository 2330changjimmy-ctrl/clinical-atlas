// Anatomical meshes adapted from Z-Anatomy (CC BY-SA 4.0). See CREDITS.md.
import structures from './structures.json'
const palette=[[254,248,232],[208,173,254],[232,113,91],[255,224,133],[255,89,79],[144,241,143],[205,102,93],[234,155,157],[194,127,104],[78,161,249],[255,218,186],[250,224,201],[69,164,226]]
function decode(data){
 const src=new DataView(data),layers=Array.from({length:12},()=>[])
 let offset=0,serial=0
 function uint(){const x=src.getUint32(offset,true);offset+=4;return x}
 function delta(){
  let x=0,s=0,b
  do{b=src.getUint8(offset++);x|=(b&127)<<s;s+=7}while(b&128)
  return (x>>>1)^-(x&1)
 }
 while(offset<data.byteLength){
  let id=uint(),rgb=palette[uint()],count=uint(),length=uint()
  const v=new Float32Array(count*3),n=v.slice(),f=new Uint32Array(length)
  for(let j=0;j<v.length;j++)v[j]=(v[j-3]||0)+delta()
  for(let j=0;j<v.length;j++)v[j]=v[j]/340+(j%3===1?90:0)
  for(let j=0;j<length;j++)f[j]=(f[j-1]||0)+delta()
  for(let j=0;j<length;j+=3){
   const a=3*f[j],b=3*f[j+1],c=3*f[j+2]
   const x=v[b]-v[a],y=v[b+1]-v[a+1],z=v[b+2]-v[a+2],u=v[c]-v[a],t=v[c+1]-v[a+1],k=v[c+2]-v[a+2]
   const nx=y*k-z*t,ny=z*u-x*k,nz=x*t-y*u
   for(let q=j;q<j+3;q++){let m=f[q]*3;n[m]+=nx;n[m+1]+=ny;n[m+2]+=nz}
  }
  for(let j=0;j<n.length;j+=3){
   const a=1/(Math.hypot(n[j],n[j+1],n[j+2])||1)
   n[j]*=a;n[j+1]*=a;n[j+2]*=a
  }
  const name=structures[serial++]
  if(id===3){
   if(name==='Spinal dura'){id=8;rgb=[210,198,180]}
   else if(/cutaneous/i.test(name)&&!/musculocutaneous/i.test(name)){id=11;rgb=[254,227,151]}
   else if(/root|spinal ganglion/i.test(name)){id=9;rgb=[255,194,87]}
   else if(/spinal cord|spinal reticular|spinal tract/i.test(name)){id=10;rgb=[255,235,177]}
  }
  layers[id].push({serial:serial-1,name,id,v,n,f,rgb,count})
 }
 if(serial!==structures.length)throw Error("Atlas version mismatch")
 return layers
}
async function fetchLayers(){
 const response=await fetch('./detail.bin?v=4')
 if(!response.ok)throw Error(response.status)
 const stream=response.body.pipeThrough(new DecompressionStream('gzip'))
 return decode(await new Response(stream).arrayBuffer())
}
import fascia from './fascia.json'
import {BufferGeometry,BufferAttribute} from 'three'

export const extra=Object.entries(fascia).map(([name,[p,t]],index)=>{
 const v=Float32Array.from(p,x=>x/1000),f=Uint32Array.from(t)
 const g=new BufferGeometry()
 g.setAttribute('position',new BufferAttribute(v,3));g.setIndex(new BufferAttribute(f,1));g.computeVertexNormals()
 return {name,serial:structures.length+index,v,f,n:g.attributes.normal.array,count:v.length/3,id:2,rgb:[237,219,185]}
})

import release from './shared15.json'
export {release}
export let originalMode=false
export const setSource15=v=>{originalMode=v==='raw'}
export const sourceLabel=()=>originalMode?'原圖':'V15 共用版'
export function label15(i){
 if(i>=structures.length+extra.length)return release.history[i]?'推估片段 · 限驗收對照':'缺失待核'
 if(!originalMode&&i in release.meshes)return '已通過指定骨面初篩 · 待專業複核'
 return i in release.history?'沿用原圖 · 有歷史試調待核':'沿用原圖 · 未逐項複核'
}
let pending
export function loadLayers(){
 return pending??=fetchLayers().catch(e=>{pending=null;throw e})
}
const cache=new WeakMap()
export function sharedLayers(raw){
 if(!cache.has(raw))cache.set(raw,raw.map(layer=>layer.map(m=>{
  const patch=release.meshes[m.serial]
  if(!patch)return m
  const v=new Float32Array(patch[0]),f=new Uint32Array(patch[1]),g=new BufferGeometry()
  g.setAttribute('position',new BufferAttribute(v,3));g.setIndex(new BufferAttribute(f,1));g.computeVertexNormals()
  return {...m,v,f,count:v.length/3,n:g.attributes.normal.array}
 })))
 return cache.get(raw)
}
export const currentLayers=raw=>!raw||originalMode?raw:sharedLayers(raw)
