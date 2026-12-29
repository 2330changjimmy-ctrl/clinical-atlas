from review1410 import *
from scipy.spatial import cKDTree
from pathlib import Path
def cache(name,d):
 path=Path('.work1410')
 path.mkdir(exist_ok=True)
 np.savez(path/name,**{str(i):v for i,(v,f) in d.items()})
def read_cache(name):
 with np.load(Path('.work1410')/(name+'.npz'),allow_pickle=False) as data:
  return {int(i):(data[i],src(int(i))[1]) for i in data.files}
initial=dict(D)
def src(i):return initial.get(i,M[i][2:])
@lru_cache(None)
def ob(i):return obj(*src(i))
for i,(v,f) in initial.items():L[i]=v.min(0);H[i]=v.max(0)
def near(v):
 return np.where(((L<=v.max(0))&(H>=v.min(0))).all(1))[0].tolist()
def touched(i,m):
 v,f=m;o=obj(v,f)
 return {j for j in near(v) if i!=j and hit(o,ob(j))}
def field(i,b,v,f):
 ix=np.concatenate(clusters(b,i,(v,f)))
 lab=labels(v,f)
 # Restrict each deformation to the affected connected components.
 w=np.zeros(len(v))
 for c in np.unique(lab[ix]):
  a=lab==c;pts=v[ix[lab[ix]==c]]
  radius=4.5 if 204<=b<=227 else 2.2 if b>=154 else 1.6
  r=cKDTree(pts).query(v[a])[0]
  w[a]=np.clip(1-r/radius,0,1)
 if b in (224,225):w*=np.clip((5-v[:,2])/4,0,1)
 return w
def dirs(b,i,s):
 if 204<=b<=227:
  if i in (2195,2196):return [[s,0,.4],[s,0,0]]
  return [[0,-1,0],[-s*.4,-1,0],[-s,-.3,0],[-s,-.4,.55],[-s,-.4,-.55]]
 if b==228:return [[s,-.1,-.55],[s,0,-.15],[0,0,-1]]
 if b in [154,155]:return [[-s,-.5,0],[0,-1,0],[-s,0,-.5]]
 if b in [62,63]:return [[s,0,.5],[s,0,0],[s,0,1],[0,0,1]]
 if b in [6,7]:return [[-s,0,0],[s,0,0],[-s,.35,0]]
 return [[0,0,1],[.4*s,0,1],[-.35*s,0,1]]
def fit(i,b,m):
 v,f=m;old=touched(i,m);w=field(i,b,v,f)
 st=scan(b,i,m);best=(int(b in old),st[2],st[4]);out=m;reason=Counter()
 baseN=normal(v,f)
 moved=(w[f].max(1)>0);ff=f[moved]
 nearIDs=set(near(np.vstack([v[ff].reshape(-1,3)-2,v[ff].reshape(-1,3)+2])))-old-{i}
 for dr in dirs(b,i,1 if v[w.argmax(),0]>=0 else -1):
  for step in [.16,.32,.5,.72,.96,1.22,1.48]:
   t=(v+w[:,None]*np.array(dr)*step).astype('f').astype(float)
   n=normal(t,ff);dot=(n*baseN[moved]).sum(1)
   if (dot<=0).any() or (np.linalg.norm(n,axis=1)<.35*np.linalg.norm(baseN[moved],axis=1)).any():
    reason['面變形']+=1;break
   part=obj(t,ff)
   j=next((j for j in nearIDs if hit(part,ob(j))),None)
   if j is not None:reason[str(j)]+=1;continue
   o=obj(t,f)
   if any(M[j][1]==M[i][1] and not hit(o,ob(j)) for j in old):reason['失去同系接觸']+=1;continue
   q=scan(b,i,(t,f));rank=(int(hit(o,ob(b))),q[2],q[4])
   if rank<best and q[4]<=st[4]+.01 and q[2]<st[2]:
    best=rank;out=t,f
   if best[:2]==(0,0):break
  if best[:2]==(0,0):break
 return out,st[2],best[1],reason.most_common(2)
if __name__=='__main__':

 d={}
 for r in records:
  b,i=int(r[1]),int(r[3])
  m=d.get(i,src(i));out,a,c,reason=fit(i,b,m)
  if c<a:d[i]=out
  print(b,i,a,c,reason,flush=True)
 cache('fits10',d)
