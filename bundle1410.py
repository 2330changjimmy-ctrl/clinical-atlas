from guard1410 import *
d=read_cache('study10')
for i in [2327,2326,1969,1970,1481,1480]:
 v,f=src(i);l=labels(v,f)
 for c in np.unique(l):
  ff=f[l[f[:,0]]==c]
  q=section(v[:,[2,1,0]],ff,-3)
  q=q[(abs(q[:,2])>10)&(q[:,1]>131)&(q[:,1]<136)]
  if len(q):print('plane',i,c,q.mean(0),q.min(0),q.max(0),flush=True)
for i,s in [(1481,1),(1480,-1),(2327,-1)]:
 v,f=d.get(i,src(i));l=labels(v,f);ix=l==3;ff=f[ix[f[:,0]]];old=touched(i,src(i))
 protected={j:risk((src(i)[0],ff),j) for j in old if j<280 or j in range(2825,2830)}
 for h in ([.56,.43,.38] if i==1481 else [.29,.19] if i==1480 else [1.03,.94,.85]):
  found=False
  for a in [0,.08,.16,.24,.32,.38,.42,.48,.52,-.08,-.16]:
   w=np.clip(1-np.maximum(0,abs(v[:,2]+3)-1.24)/3,0,1)*ix*np.clip((abs(v[:,0])-7)/4,0,1)
   t=(v+w[:,None]*[s*a,h if i==2327 else -h,0]).astype('f').astype(float)
   if np.any((normal(t,ff)*normal(src(i)[0],ff)).sum(1)<=0):continue
   o=obj(t,ff)
   if any(hit(o,ob(j)) for j in near(t[ix]) if j!=i and j not in old):continue
   if any(any(x>y for x,y in zip(risk((t,ff),j),r)) for j,r in protected.items()):continue
   if hit(o,ob(224 if s==1 else 225)):continue
   if any(M[j][1]==M[i][1] and not hit(obj(t,f),ob(j)) for j in old):continue
   print('chosen',i,h,a,flush=True);d[i]=t,f;found=True;break
  if found:break
cache('bundle10',d)
save(d)
