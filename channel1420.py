from base1420 import *
def wall(i,b,vecs):
 v,f=src(i);base=touched(i,(v,f));old={j:count((v,f),j) for j in base}
 u=v.copy();best=risk((u,f),b)
 pts=contacts((u,f),b)
 for p in pts[np.linspace(0,len(pts)-1,10).astype(int)]:
  for radius in [.7,1.4,2.2]:
   w=local(u,f,[p],radius)
   for direction in vecs:
    for h in [.24,.1,.045,.018]:
     t=(u+w[:,None]*np.array(direction)*h).astype('f').astype(float)
     if not safe(v,t,f) or np.max(np.linalg.norm(t-v,axis=1))>.45:continue
     r=risk((t,f),b)
     if r>=best or r[1]>best[1]:continue
     o=obj(t,f)
     if any(hit(o,ob(j)) for j in set(near(t))-base-{i}):continue
     if any(meshcount(o,j)>old[j] for j in base):continue
     if any(not hit(o,ob(j)) for j in base if M[j][1]==M[i][1] or j in range(228,251)):continue
     if any(risk((t,f),j)[0]>risk((v,f),j)[0]for j in base if j<280):continue
     best=r;u=t
 print(i,risk((v,f),b),best)
 return u,f
for i,m in read_cache('back20').items():
 initial[i]=m;L[i]=m[0].min(0);H[i]=m[0].max(0)
ob.cache_clear()
d={}
for i,s in [(2166,1),(2169,-1)]:
 d[i]=wall(i,228,[[s,0,-1],[s,.5,-1],[s,-.5,-1],[s*.25,0,-1],[0,0,-1]])
cache('channel20',d)
