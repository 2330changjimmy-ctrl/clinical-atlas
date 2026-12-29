from guard1410 import *
d=read_cache('guard10c')
for i in [2471,2469,2166,2169,2319,2321]:
 v,f=src(i);old=touched(i,(v,f));s=1 if i in [2471,2166,2319] else -1
 b=(6 if s==1 else 7) if i>2400 else 228
 protect={j:risk((v,f),j) for j in old if j<280 or j in [1295,1296,1952,2566] or 2825<=j<=2829}
 val=protect[b];best=val;print(i,protect,flush=True)
 if i>2400:
  w=field(i,b,v,f);trials=[(w,[x*s,y,z])for x in [-.13,0,.12,.24] for y in [.45,.63,.81,-.53,-.71] for z in [0,.22,-.3]]
 else:
  trials=[(np.clip(1-abs(v[:,1]-y)/a,0,1),[x*s,0,z]) for y in np.arange(133,141,.5) for a in [1.4,3] for x,z in [(.15,0),(.23,-.1),(.35,-.16),(.08,.03),(-.05,-.12),(0,-.15),(.14,.07),(.45,-.32)]]
 for w,delta in trials:
  t=(v+w[:,None]*delta).astype('f').astype(float)
  if (np.sum(normal(v,f)*normal(t,f),axis=1)<=0).any():continue
  m=t,f;rank=risk(m,b)
  if rank>=best or rank[1]>val[1]:continue
  if any(any(a>z for a,z in zip(risk(m,j),r))for j,r in protect.items() if j!=b):continue
  n=touched(i,m)
  if n-old or any(M[j][1]==4 for j in old-n):continue
  print(i,rank,delta,flush=True);best=rank;d[i]=m
  if best==(0,0):break
cache('study10',d)
