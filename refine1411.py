from fit1411 import *
d=read_cache('pass11')
def save(i,m):
 if not np.array_equal(m[0],src(i)[0]):d[i]=m
 k=np.argmax(np.linalg.norm(m[0]-src(i)[0],axis=1))
 print(i,m[0][k]-src(i)[0][k],flush=True)
for i,h in [(1481,-.39),(2327,.43),(1970,-.54),(1480,-.49)]:
 m=d.get(i,src(i));v,f=m;l=labels(v,f)
 for width in [5,7,4,8]:
  w=np.clip(1-np.maximum(0,abs(v[:,2]+3)-1.15)/width,0,1)*(l==3)
  w=w*w*(3-2*w)
  t=tryshift(i,m,w,[[0,h*a,0]for a in [1,.86,.68,.52,.36,.19]])
  print(width,i,(t[0]-v)[w==1].mean(0),flush=True)
  if t is not m:
   m=t;break
 save(i,m)
for s in [1,-1]:
 for i in ([2166,2319] if s==1 else [2169,2321]):
  m=src(i)
  for y in [132.5,134,136,138,140,142]:
   w=np.clip(1-abs(m[0][:,1]-y)/2,0,1)
   m=tryshift(i,m,w,directions(228,i,s),228)
  save(i,m)
 for i in ([1376,1455,1502] if s==1 else [1375,1453,1500]):
  m=src(i);x,y,z=m[0].T
  if i<1400:
   w=np.interp(y,[152,152.43,152.89,153.16],[0,1,1,0])
   m=tryshift(i,m,w,[[s*a,0,-a*.35] for a in ([.1,.07,.04] if s==1 else [.27,.24,.19,.12,.08])])
  elif i<1500:
   w=np.interp(y,[90,90.5,91,91.55],[0,1,1,0])*np.clip((26.22-abs(x))/.45,0,1)
   m=tryshift(i,m,w,[[0,0,a] for a in [.12,.09,.06,.03]])
  else:
   j=2307 if s==1 else 2305
   for h in [85,82,79,76,73]:
    w=np.clip(1-abs(y-h)/1.6,0,1)
    m=tryshift(i,m,w,[[s*a,0,z0] for a in [.34,.21,.09] for z0 in [.12,0,.24]],j)
  save(i,m)
cache('next11',d)
a=contacts10({i:src(i) for i in d});b=contacts10(d)
print('added',b.keys()-a.keys(),'lost',a.keys()-b.keys())
for p in sorted(a.keys()&b.keys()):
 if b[p][0]>a[p][0]:print(p,a[p][0],b[p][0])
