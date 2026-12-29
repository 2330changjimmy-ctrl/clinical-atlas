from routes1412 import *
d=read_cache('chest12')
for s,i,j,mus,vein,lung in [(1,2166,228,1295,2319,2826),(-1,2169,228,1296,2321,2829)]:
 v,f=src(i);y=v[:,1];best=risk((v,f),j)
 print(i,v[y<136].min(0),v[y<136].max(0))
 for hi in [135.5,136.5,137.5,139,141]:
  for scale in [.04,.4]:
   w=smooth(v,f,blend((y-132.6)/(hi-132.6))*blend((131.5-y)/1.9),scale)
   for t,dr in menu(i,(v,f),w,[[s*x,0,z] for x in [.72,.58,.45,.28,.13,.07,0] for z in [0,-.05,-.15,-.27,-.45,-.58,.08,.18]],j,[vein]):
    rank=risk(t,j)
    if rank<best and rank[1]<=21 and all(risk(t,k)[0]<=risk((v,f),k)[0] for k in [mus,lung,vein]):
     best=rank;d[i]=t;print('chest',i,hi,scale,dr,best)
for s,i,j in [(1,2213,88),(-1,2212,89)]:
 v,f=src(i);p=contacts((v,f),j);best=risk((v,f),j)
 for width in [.7,1.25,1.8,2.6]:
  w=local(v,f,p,width)
  for t,dr in menu(i,(v,f),w,[[s*x,y,z] for z in [.35,.25,.15,.08,.04] for y in [-.4,-.24,-.12,0,.12,.24] for x in [-.28,-.14,0,.14,.28]],j,[505,506,525,526,553,554,569,570,2229,2232]):
   rank=risk(t,j)
   if rank<best and rank[1]<=32:
    best=rank;d[i]=t;print(i,width,dr,best)
 if i not in d:d[i]=src(i)
cache('corridor12',d)
