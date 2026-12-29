from fit1411 import *
d=read_cache('pass11')
for i,h in [(1481,-.36),(2327,.39),(1970,-.56),(1480,-.43)]:
 m=d.get(i,src(i));v,f=m;l=labels(v,f);best=0
 for a,b in [(6,3),(4,3),(5,2),(2,4),(3,3),(4,5),(3,2),(2,2),(3,4),(5,4),(6,6),(7,3)]:
  w=np.interp(v[:,2],[-5-a,-4.25,-1.8,-1+b],[0,1,1,0])*(l==3)
  t=tryshift(i,m,w,[[0,h*c,0]for c in [1,.86,.68,.52,.36] if c>best])
  if t is not m:
   best=(t[0]-v)[w==1,1].mean()/h
   print(i,a,b,best,flush=True);d[i]=t
  if best>.99:break
cache('van11',d)
