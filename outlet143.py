"""Reproduce the bilateral audit and isolated, opt-in teaching candidate."""
from rebuild import *
from functools import lru_cache
from refine11 import normal
from collections import Counter
scale=1710.5/180
raw=list(read('detail.bin'))
M=raw.copy()
for k in (8,11,12):
 for s,d in json.load(open('candidate%d.json'%k))['meshes'].items():
  i=int(s);v,f=d if k!=11 else (d,M[i][3])
  M[i]=(*M[i][:2],np.reshape(v,(-1,3)),np.reshape(f,(-1,3)))
def gpu(m):return [(*o[:2],o[2].astype('f').astype(float),o[3]) for o in m]
raw=gpu(raw);M=gpu(M)
alt=M.copy()
for i in (1401,1400):
 v,f=M[i][2:];g=labels(v,f)
 w=np.clip(np.minimum((v[:,1]-155.58)/.8,(157.59-v[:,1])/.52),0,1)*(g==6)
 u=v.copy();u[:,2]+=.075*w*w*(3-2*w)
 u=u.astype('f').astype(float)
 mask=np.any(w[f]>0,axis=1)
 assert (normal(u,f[mask])*normal(v,f[mask])).sum(1).min()>0
 assert np.array_equal(v[g!=6],u[g!=6]) and np.max(abs(u-v))<.07501
 alt[i]=(*M[i][:2],u,f)
data={};rows=[];sections=[]
def sample(a,b):
 r=fcl.CollisionResult()
 if fcl.collide(a,b,fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),r):return r.contacts[0].pos.round(6).tolist()
def ray(m,x,y):
 v,f=m[2:];a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
 d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
 s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d
 t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
 return (a[:,2]+s*u[:,2]+t*w[:,2])[(s>=0)&(t>=0)&(s+t<=1)]
def section(v,f,x):
 t=v[f];a=t.reshape(-1,3);b=np.roll(t,-1,axis=1).reshape(-1,3)-a
 z=np.divide(x-a[:,0],b[:,0],out=np.full(len(b),-1.),where=b[:,0]!=0)
 return (a+z[:,None]*b)[(z>=0)&(z<=1)]
for ver,m in [('0',raw),('4',M),('5',alt)]:
 @lru_cache(None)
 def O(j):return obj(*m[j][2:])
 L=np.array([v.min(0) for _,_,v,f in m]);H=np.array([v.max(0) for _,_,v,f in m])
 data[ver]={}
 for side,i,sc,rib,rib2,art,vein,va,trunks in [('左',1401,740,216,221,1968,2413,2164,[1387,1393,1397]),('右',1400,741,217,220,1965,2414,2162,[1385,1390,1396])]:
  v,f=m[i][2:];g=labels(v,f);assert g.max()==6
  D=data[ver][i]=dict(parts=[],hits=[],order={},tests=[])
  if ver=='5':D['v']=v.ravel().tolist()
  parts=[f[g[f[:,0]]==h] for h in range(7)]
  for h,r in enumerate(parts):
   u=v[g==h];p=obj(v,r);hits=[]
   for j in np.where(((L<=u.max(0))&(H>=u.min(0))).all(1))[0].tolist():
    if j==i:continue
    pt=sample(p,O(j))
    if pt:hits.append([i,j,*pt])
   D['parts'].append(dict(f=r.ravel().tolist(),hits=hits))
   for j in sorted({e[1] for e in hits}|{sc,sc+2,sc+4,rib,art,vein,va,254,*trunks}):
    rows.append([ver,side,h+1,j,m[j][0],int(hit(p,O(j))),round(distance(p,O(j))*scale,4)])
   for k in range(h):
    a=obj(v,parts[k])
    rows.append([ver,side,h+1,i,'片段 '+str(k+1),int(hit(p,a)),round(distance(p,a)*scale,4)])
  D['hits']=[e for p in D['parts'] for e in p['hits']]
  for j,k in [(sc,rib),(sc+2,rib),(sc+4,rib2),(art,sc),(art,sc+2),(vein,sc),(art,rib),(vein,rib),(art,vein)]+[(q,b) for q in [sc,sc+2,sc+4] for b in [252,253,254,255,256,257]]:
   D['tests'].append([j,k,int(hit(O(j),O(k))),round(distance(O(j),O(k))*scale,4)])
   rows.append([ver,side,m[j][0],k,m[k][0],*D['tests'][-1][2:]])
  for name,a,b in [*(('片段%d'%(h+1),v,r) for h,r in enumerate(parts[:5])),('鎖骨下動脈',*m[art][2:]),('鎖骨下靜脈',*m[vein][2:])]:
   stats=Counter()
   for x in np.linspace(3,5.5,51)*(1 if side=='左' else -1):
    q=section(a,b,x)
    if not len(q):continue
    y=(q[:,1].min()+q[:,1].max())/2
    fore=ray(m[sc],x,y);back=ray(m[sc+2],x,y)
    lo,hi=q[:,2].min(),q[:,2].max()
    if name=='鎖骨下靜脈':s=2 if not len(fore) else int(lo<=max(fore))
    else:s=2 if not len(fore) or not len(back) else int(not(max(back)<lo and hi<min(fore)))
    stats[s]+=1
    sections.append([ver,side,name,x,y,lo,hi,max(back,default=''),min(fore,default=''),max(fore,default=''),['符合','待查','邊界不足'][s]])
   D['order'][name]=[stats[k] for k in range(3)]
  print(ver,side,D['order'],[q[:3] for q in D['tests'][:9]],flush=True)
for i in (1401,1400):
 def contacts(v):return {(h,r[1]) for h,p in enumerate(data[v][i]['parts']) for r in p['hits']}
 before,after=contacts('4'),contacts('5')
 print(i,'added',after-before,'removed',before-after)
 assert not after-before and before-after=={(6,254),(6,900+1401-i)}
 assert data['4'][i]['order']==data['5'][i]['order']
def save(name,h,rs):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([h.split(),*rs])
save('outlet143','版 側 結構或片段 對象ID 對象 相交 表面間距估計mm',rows)
save('sections143','版 側 結構 X Y Z後 Z前 中斜角肌前緣 前斜角肌後緣 前斜角肌前緣 判定',sections)
json.dump(data,open('outlet143.json','w'),ensure_ascii=False,separators=(',',':'))
