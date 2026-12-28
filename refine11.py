"""Cumulative V8.1–V11 geometry. Run from repository root."""
from rebuild import *
import tempfile,os,junctions,shutil
from functools import lru_cache
def save(n,rows):
 with open(n+'11.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
def load(n):return json.load(open(n+'.json'))
def key(i,j):return (max(i,j),min(i,j))
def roots(v,f):
 g=labels(v,f);u=v.copy()
 for h,x,y,z in [(0,1.9,0,-.09),(1,2.2,.1,-.21)]:
  w=np.maximum(0,1-((abs(v[:,0])-x)/.65)**2)**2*(g==h)
  u+=w[:,None]*[0,y,z]
 return u.astype('f').astype(float)
def normal(v,f):
 a,b,c=v[f].transpose(1,0,2)
 return np.cross(b-a,c-a)
def run(base):
 M=base.copy();p=load('candidate8')
 for i,(v,f) in p['meshes'].items():
  i=int(i);M[i]=(*M[i][:2],np.reshape(v,(-1,3)).astype('f').astype(float),np.reshape(f,(-1,3)))
 H={tuple(r[:2]):r[2:] for r in load('detailHits') if all(str(i) not in p['meshes'] for i in r[:2])}
 H.update({tuple(r[:2]):r[2:] for r in p['hits']})
 prev=M.copy();steps=load('steps11')
 allowed={key(1400,2162):'8.1',key(1401,2164):'8.1'}
 for i in (1400,1401):M[i]=(*M[i][:2],roots(*M[i][2:]),M[i][3])
 for stage,i,j,center,radius,d in steps:
  v,f=M[i][2:]
  w=np.maximum(0,1-((v-center)**2).sum(1)/radius**2)**2
  M[i]=(*M[i][:2],(v+w[:,None]*d).astype('f').astype(float),f)
  allowed[key(i,j)]=stage
 ids={1400,1401}|{s[1] for s in steps}
 L=np.array([v.min(0) for _,_,v,f in M]);U=np.array([v.max(0) for _,_,v,f in M])
 G={k:v for k,v in H.items() if ids.isdisjoint(k)}
 @lru_cache(None)
 def get(i,old=False):return obj(*(prev if old else M)[i][2:])
 rows=[['ID','名稱','最大位移mm','法向偏轉超過90度','新增退化面']]
 meshes={}
 for i in sorted(ids):
  n,k,v,f=M[i];u=prev[i][2]
  a,b=normal(u,f),normal(v,f)
  rows.append([i,n,round(np.linalg.norm(v-u,axis=1).max()*1710.5/180,4),int(((a*b).sum(1)<0).sum()),int((a.any(1)&~b.any(1)).sum())])
  assert np.isfinite(v).all() and np.array_equal(f,prev[i][3]) and not any(rows[-1][-2:]),rows[-1]
  meshes[i]=v.ravel().tolist()
  for j in np.where(((L<=U[i])&(U>=L[i])).all(1))[0].tolist():
   if j==i or j in ids and j<i:continue
   x,y=key(i,j);r=fcl.CollisionResult()
   if fcl.collide(get(x),get(y),fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),r):
    G[x,y]=np.round(r.contacts[0].pos,5).tolist()
 print('changes',len(ids),len(H)-len(G),'unexpected',G.keys()-H.keys(),H.keys()-G.keys()-allowed.keys(),allowed.keys()-(H.keys()-G.keys()),flush=True)
 assert not G.keys()-H.keys() and H.keys()-G.keys()==allowed.keys()
 save('mesh',rows)
 changes=[['階段','ID1','ID2','結構一','結構二','V8樣點X','Y','Z','V11間距mm']]
 for (a,b),stage in allowed.items():
  changes.append([stage,a,b,M[a][0],M[b][0],*H[a,b],round(distance(get(a),get(b))*1710.5/180,5)])
 save('changes',changes)
 with tempfile.TemporaryDirectory() as tmp:
  cwd=Path.cwd()
  for i,v in meshes.items():p['meshes'][str(i)]=[v,M[i][3].ravel().tolist()]
  try:
   os.chdir(tmp);json.dump(p,open('candidate.json','w'));junctions.check(base)
   assert all(r[-1]=='1' for r in list(csv.reader(open('junctions7.csv')))[1:])
   shutil.copy('junctions7.csv',cwd/'junctions11.csv')
  finally:os.chdir(cwd)
 corridor(base,prev,M)
 checkChannels(M,get)
 from channels11 import routes
 data=routes(M,H,G,get,changes[1:])
 data.update(meshes=meshes,hits=[[*k,*v] for k,v in G.items() if not ids.isdisjoint(k)])
 json.dump(data,open('candidate11.json','w'),ensure_ascii=False,separators=(',',':'))
def checkChannels(M,get):
 rows=[['側','根片段','組織','間距mm','相交']]
 for side,i,j in [('左',1401,[740,742,744,216,130,1968,2413,2164]),('右',1400,[741,743,745,217,131,1965,2414,2162])]:
  v,f=M[i][2:];g=labels(v,f)
  for h in range(7):
   o=obj(v,f[g[f[:,0]]==h])
   for k in j:
    rows.append([side,h+1,M[k][0],round(distance(o,get(k))*1710.5/180,5),int(hit(o,get(k)))])
    if h<5:assert not rows[-1][-1],rows[-1]
 save('roots',rows)
def corridor(M,prev,now):
 # Intersect an anterior-posterior line with triangle faces.
 def zrange(m,x,y):
  v,f=m[2:];a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
  d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
  s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d
  t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
  keep=(s>=0)&(t>=0)&(s+t<=1)
  return (a[:,2]+s*u[:,2]+t*w[:,2])[keep]
 rows=[['版本','側','根片段','X','Y中點','Z後緣','Z前緣','中斜角肌前緣','前斜角肌後緣','局部前後順序']]
 for version,m in [('原版',M),('V8',prev),('V11',now)]:
  for side,i,j in [(1,1401,740),(-1,1400,741)]:
   v,f=m[i][2:];lab=labels(v,f)
   for k in range(5):
    tri=v[f[lab[f[:,0]]==k]];u=tri.reshape(-1,3);d=np.roll(tri,-1,axis=1).reshape(-1,3)-u
    for pos in np.arange(3,5.51,.25):
     x=side*pos
     t=np.divide(x-u[:,0],d[:,0],out=np.full(len(d),-1.),where=d[:,0]!=0)
     q=(u+t[:,None]*d)[(t>=0)&(t<=1)]
     if not len(q):continue
     y=(q[:,1].min()+q[:,1].max())/2
     a=zrange(m[j],x,y);b=zrange(m[j+2],x,y)
     front=min(a,default=None);back=max(b,default=None)
     lo,hi=min(q[:,2]),max(q[:,2])
     state='邊界不足' if not len(a) or not len(b) else '符合' if back<lo and hi<front else '需複核'
     rows.append([version,'左' if side==1 else '右',k+1,x,y,lo,hi,back,front,state])
  from collections import Counter
  print(version,Counter(r[-1] for r in rows if r[0]==version))
 save('corridor',rows)
if __name__=='__main__':run(list(read('detail.bin')))
