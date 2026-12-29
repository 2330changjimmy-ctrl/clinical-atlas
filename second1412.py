from routes1412 import *
d=read_cache('trial12')
for i,sign in [(2327,1),(1970,-1)]:
 v,f=d[i];top=0
 for center,width in [(-2.35,2),(-2.1,1.25),(-2,3),(-1.7,2),(-2.65,4)]:
  w=smooth(v,f,blend((abs(v[:,2]-center)-.6)/width)*(labels(v,f)==3),.05)
  for t,dr in menu(i,(v,f),w,[[x,h*sign,z] for h in [.22,.16,.1,.06] if h>top for x in [0,-.05,.05,-.09,.09] for z in [0,.06,-.06]]):
   d[i]=t;top=abs(dr[1]);print(i,center,width,dr);break
  if top>.2:break
for row in todo:
 b,i=int(row[1]),int(row[3]);s=np.sign(float(row[5]))
 if b not in [228,154,155,88,89,82,83,86,87,120,121,218,219,226,227,214,220]:continue
 m=d.get(i,src(i));start=risk(m,b);best=start
 for ix in clusters(b,i,m)[:4]:
  if not len(ix):continue
  for radius in ([1.3,2.6] if b>=200 else [.65,1.15]):
   v,f=m;w=local(v,f,v[ix],radius)
   protect=[]
   if b==228:
    dirs=[[s*x,0,z] for x in [.3,.16,.08,.04,0] for z in [-.11,-.055,-.025,0,.03]]
   elif b<130:
    dirs=[[s*x,y,z]for z in [.25,.14,.07,.03] for x,y in [(0,0),(.09,0),(-.09,0),(0,.09),(0,-.09)]]
    protect=[525,526,553,554,1176,1177]
   elif b<200:
    dirs=[[-s*x,y,z]for x in [.12,.07,.03,0]for y in [-.08,0,.08]for z in [-.13,-.06,0,.06,.13]]
    protect=range(1550,1950)
   else:dirs=directions(b,i,s)
   for t,dr in menu(i,(v,f),w,dirs,b,protect):
    rank=risk(t,b)
    if rank<best and rank[1]<=start[1]:
     best=rank;m=t;d[i]=m
 print(b,i,*start,'>',*best)
 cache('second12',d)
