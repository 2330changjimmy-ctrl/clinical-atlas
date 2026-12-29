from routes1412 import *
d={}
for s,i,mus,lung,vein,nodes in [(1,2166,1295,2826,2319,2739),(-1,2169,1296,2829,2321,2740)]:
 v,f=src(i);y=v[:,1]
 print(i,'neighbours',[(j,M[j][0])for j in touched(i,src(i)) if j>2600])
 for h in range(130,143):
  q=section(v[:,[1,0,2]],f,h)
  if len(q):
   x,z=q[:,1:].mean(0)
   from local146 import ray
   print(h,round(x,2),round(z,2),*[ray(M[j],x,h).round(2) for j in [228,mus,lung]])
 # Keep lung entry, distal branches and sternum fixed. Compare each parasternal course against all three.
 best=risk((v,f),228)
 for lo,hi in [(128,137),(129,139),(130,141),(133,142),(127,141)]:
  w=smooth(v,f,blend((abs(y-(hi+lo)/2)-(hi-lo)*.22)/((hi-lo)*.28)),.22)
  for t,dr in menu(i,(v,f),w,[[s*x,0,z] for x in [.45,.3,.2,.12,.07,.03,0] for z in [-.3,-.18,-.09,-.04,0,.03,.07]],228,[vein,nodes]):
   rank=risk(t,228)
   if rank<best and rank[1]<=21 and all(risk(t,j)[0]<=risk((v,f),j)[0] for j in [mus,lung,vein]):
    best=rank;d[i]=t;print('chest',i,lo,hi,dr,best)
# Fit right vagus to a short anterior-lateral corridor behind vessels, avoiding scalene.
i=1375;v,f=src(i);y=v[:,1]
best=0
for width in [.35,.55,.72,1.2]:
 w=smooth(v,f,blend((abs(y-152.65)-.25)/width),.04)
 for t,dr in menu(i,(v,f),w,[[-x,0,z] for x in [.31,.27,.24,.2,.14,.09,.05] if x>best for z in [0,.03,.07,.12,.18,.22,.28]]):
  best=-dr[0];d[i]=t;print('vagus',dr);break
cache('chest12',d)
