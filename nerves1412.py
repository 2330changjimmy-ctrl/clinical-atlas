from routes1412 import *
d={}
for s in [1,-1]:
 for i in ([1376,1455,1502] if s==1 else [1375,1453,1500]):
  v,f=src(i);x,y,z=v.T;m=(v,f)
  if i<1500:
   if i<1400:
    raw=blend((abs(y-152.64)-.27)/.85)
    dirs=[[s*a,0,z0] for a in ([.12,.08,.04] if s==1 else [.32,.28,.25,.18,.12,.06]) for z0 in [-.06,0,-.13]]
   else:
    raw=blend((abs(y-90.91)-.16)/.52)*blend((abs(x)-25.87)/.3)
    dirs=[[s*a,0,h] for h in [.12,.09,.06,.04] for a in [0,.025,-.025]]
   w=smooth(v,f,raw,.045)
   for t,dr in menu(i,m,w,dirs,protect=range(1900,2600)):
    print(i,dr);d[i]=t;break
  else:
   a,b=(2307,2481) if s==1 else (2305,2478)
   def rank(t):return (count(t,a),count(t,b))
   print(i,rank(m))
   for h in [86.1,84.3,81.6,78.8,76,73]:
    p=np.vstack([contacts(m,j) for j in (a,b)])
    p=p[abs(p[:,1]-h)<1.5]
    if not len(p):continue
    best=rank(m)
    for width in [2.2,1.3,3.3]:
     w=local(*m,p,width)*blend((y-86.8)/1.3)
     for t,dr in menu(i,m,w,[[s*r,0,z0] for r in [.45,.25,.1,0] for z0 in [.15,.3,.48,.06,0]]):
      k=rank(t)
      if sum(k)<sum(best) and all(q<=r for q,r in zip(k,best)):
       best=k;d[i]=t
     m=d.get(i,m)
    print(i,h,best)
cache('nerves12',d)
