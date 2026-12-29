from joint1413 import *
d=read_cache('bundle13')
for row in pending:
 b,i=int(row[1]),int(row[3]);s=np.sign(float(row[5]))
 if not 200<=b<228:continue
 m=d.get(i,src(i));v,f=m;best=risk(m,b)
 print('rib',b,i,*best)
 for radius in [1,1.7,2.4]:
  p=contacts(m,b)
  if not len(p):break
  # Separate distant contacts before fitting each local path.
  while len(p):
   ix=np.linalg.norm(p-p[0],axis=1)<1.1;pts=p[ix];p=p[~ix]
   v,f=m;w=local(v,f,pts,radius)
   if i in (1480,1481,2326,2327):
    w*=blend((1.5-abs(v[:,2]+3))/.45)
   dirs=[[s*x,y,z] for h in [.36,.2,.11,.055,.025] for x,y,z in [(0,-h,0),(h,0,0),(0,0,h),(0,0,-h),(-h,0,0),(h,-h,0),(0,-h,h),(0,-h,-h),(-h,-h,0)]]
   for t,dr in menu(i,(v,f),w,dirs,b):
    cost=risk(t,b)
    if cost<best and cost[1]<=best[1] and safe(src(i)[0],t[0],f):
     m=t;best=cost;d[i]=t
     if not sum(cost):break
  if not sum(best):break
 print('end',b,i,*best)
 cache('rib13',d)
