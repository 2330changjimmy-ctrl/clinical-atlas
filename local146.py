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
L=np.array([v.min(0) for _,_,v,f in M]);H=np.array([v.max(0) for _,_,v,f in M])
@lru_cache(None)
def O(j):return obj(*M[j][2:])
def contacts(i,v,f):
 o=obj(v,f)
 return {int(j) for j in np.where(((L<=v.max(0))&(H>=v.min(0))).all(1))[0] if i!=j and hit(o,O(j))}
def points(v,f,j):
 r=fcl.CollisionResult()
 fcl.collide(obj(v,f),O(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r)
 return np.array([q.pos for q in r.contacts])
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
def split(v,f):
 # Clip at each change in slope so adjacent faces share new edge vertices.
 v=list(v)
 for x in [15.3,15.9,16.6,17.3,17.9]:
  cache={};faces=[]
  def point(i,j):
   key=tuple(sorted([i,j]))
   if key not in cache:
    a,b=v[i],v[j];cache[key]=len(v);v.append(a+(b-a)*((x-abs(a[0]))/(abs(b[0])-abs(a[0]))))
   return cache[key]
  for face in f:
   left=[];right=[]
   for i,j in zip(face,[*face[1:],face[0]]):
    (left if abs(v[i][0])<x else right).append(i)
    if (abs(v[i][0])<x)!=(abs(v[j][0])<x):
     k=point(i,j);left.append(k);right.append(k)
   for p in [left,right]:
    for k in range(2,len(p)):faces.append([p[0],p[k-1],p[k]])
  f=np.array(faces)
 return np.array(v),f
def move(v,dy,dz):
 w=np.interp(abs(v[:,0]),[15.3,15.9,16.6,17.3,17.9],[0,.12,.5,.88,1])
 return (v-w[:,None]*[0,dy,dz]).astype('f').astype(float)
if __name__=='__main__':
 edits={};audit=[];hits=[];rows=[]
 for i,bone,dy,dz in [(2245,90,1.2,1.25),(2242,91,1.2,1.25),(2410,90,.925,.925),(2406,91,.925,.925)]:
  v,f=split(*M[i][2:]);t=move(v,dy,dz)
  n,m=normal(v,f),normal(t,f)
  cosine=((m*n).sum(1)/np.linalg.norm(n,axis=1)/np.linalg.norm(m,axis=1)).min()
  assert cosine>.7 and np.array_equal(t[abs(v[:,0])<15.3],v[abs(v[:,0])<15.3])
  assert labels(t,f).max()==labels(*M[i][2:]).max()
  edits[i]=(t,f)
  print(i,cosine)
 for i,(t,f) in edits.items():
  bone=90 if i in (2245,2410) else 91
  mate={2245:2410,2242:2406,2410:2245,2406:2242}[i]
  before=contacts(i,*M[i][2:])
  after=contacts(i,t,f)-set(edits)
  for j,(u,g) in edits.items():
   if j!=i and hit(obj(t,f),obj(u,g)):after.add(j)
  print(i,before-after,after-before)
  assert before-after=={bone,mate} and not after-before
  for j in sorted(after):
   p=points(t,f,j)[0]
   hits.append([i,j,*p.tolist()])
  def inside(v):return int(sum((ray(M[bone],x,y)>z).sum()%2 for x,y,z in v))
  v0=M[i][2]
  assert inside(t)==0 and inside(v0)>0
  audit.append([i,bone,inside(v0),inside(t),sorted(before),sorted(after)])
  for x in [15,16,16.5,17,18,19]:
   for name,(a,b) in [('V12',M[i][2:]),('V14.6',(t,f))]:
    q=section(a,b,x if bone==90 else -x)
    rows.append([i,name,x,len(q),inside(q)])
 json.dump(dict(meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in edits.items()},hits=hits,audit=audit),open('local146.json','w'))
 with open('local146.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['物件','版本','矢狀面絕對座標','邊與切面交點數含重複','射線估計骨內交點數含重複'],*rows])
 print(audit)
