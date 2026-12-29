from base1411 import *
def protected(i,j):
 return j<280 or j in [1295,1296,1952,2566,2863,1325,1326] or 2825<=j<=2829 or (i in [2212,2213,2393,2395,2399,2400] and j in [1142,1143,1154,1155,1158,1159,1248,1249])
def tryshift(i,m,w,directions,target=None):
 v,f=m;ff=f[(w[f]>0).any(axis=1)]
 if not len(ff):return m
 old=obj(v,ff);n0=normal(v,ff);a0=np.linalg.norm(n0,axis=1)
 points0=v[np.unique(ff)]
 ids=set(near(np.array([points0.min(0)-1.6,points0.max(0)+1.6])))-{i}
 seen={j for j in ids if hit(old,ob(j))}
 safe={j:risk((v,ff),j) for j in seen if protected(i,j) and j!=target}
 start=risk((v,ff),target) if target else None
 best=start;out=m
 for dr in directions:
  t=(v+w[:,None]*dr).astype('f').astype(float)
  nn=normal(t,ff);length=np.linalg.norm(nn,axis=1)
  if (length<.45*a0).any() or (length>2*a0).any() or ((n0*nn).sum(1)<.45*length*a0).any():continue
  o=obj(t,ff)
  if any(hit(o,ob(j)) for j in ids-seen):continue
  if target:
   rank=risk((t,ff),target)
   if rank>=best or rank[1]>start[1]:continue
  if any(any(x>y for x,y in zip(risk((t,ff),j),r)) for j,r in safe.items()):continue
  if any(M[j][1]==M[i][1] and not hit(o,ob(j)) for j in seen):continue
  if not target:return t,f
  best=rank;out=t,f
  if best==(0,0):break
 return out
def directions(b,i,s):
 if b==228:return [[s*x,0,z]for x in [.36,.24,.1,.05,0]for z in [-.18,-.075,0,.05]]
 if b<130:return [[x*s,y,z] for z in [.6,.39,.22,.105] for x,y in [(0,0),(.3,0),(-.3,0),(0,.26),(0,-.26),(.12,.15),(-.12,-.15)]]
 if b in [154,155]:return [[-s*x,-y,z] for x in [.38,.23,.11,0] for y,z in [(0,-.16),(.22,0),(.1,.12),(.05,0)]]
 if i in [2195,2196]:return [[x*s,0,z]for x in [.6,.36,.15]for z in [0,.24,-.25]]
 return [[s*x,-y,z]for y in [.76,.53,.32,.16]for x,z in [(0,0),(.2,0),(.4,-.08),(-.14,.1),(0,-.3),(0,.25),(.1,-.15)]]
def optimize(d,b,i,s):
 m=d.get(i,src(i));v,f=m
 for radius in ([2.6,1.35,4.5] if b>200 else [1.5,.85,2.6]):
  pieces=clusters(b,i,m)
  if not pieces:break
  l=labels(v,f)
  for ix in pieces[:3]:
   if len(ix)<2:continue
   # Limit changes to this segment and blend into adjacent geometry.
   v,f=m;w=np.clip(1-cKDTree(v[ix]).query(v)[0]/radius,0,1)*(l==l[ix[0]])
   m=tryshift(i,m,w,directions(b,i,s),b)
 if m is not src(i) and not np.array_equal(m[0],src(i)[0]):d[i]=m
 print(b,i,risk(src(i),b),risk(m,b),flush=True)
if __name__=='__main__':
 d={}
 for r in todo:optimize(d,int(r[1]),int(r[3]),np.sign(float(r[5])))
 cache('pass11',d)
