from base1414 import *
from joint1413 import safe
arches=[2213,2212,2232,2229,2400,2399,2395,2393]
def trial(i,b,m,sign,cranial=False):
 v,f=m;pts=contacts(m,b)
 if not len(pts):return m
 # Treat each local contact as its own path anchor. Hold adjacent arcs and tendon routes fixed.
 start=best=risk(m,b);chosen=m
 for r in [.42,.78,1.2]:
  for p in [pts.mean(0),pts[np.argmin(pts[:,0])],pts[np.argmax(pts[:,0])]]:
   w=local(v,f,np.array([p]),r)
   if not w.any():continue
   if cranial:
    dirs=[[-sign*h,y*h,z*h]for h in [.19,.12,.07,.035,.015]for y in [-1,0,1]for z in [-1,0,1]]
   else:
    dirs=[[sign*h*x,h*y,h*z] for h in [.18,.11,.065,.035,.018]for x,y in [(0,0),(1,0),(-1,0),(0,1),(0,-1),(-1,1),(1,-1),(1,1),(-1,-1)] for z in [1,.25]]
   for t,dr in menu(i,m,w,dirs,b,range(280,2300) if cranial else list(range(280,1350))+arches+([2225,2227] if i in (2232,2229) else [])):
    rank=risk(t,b)
    if (rank[0]<=best[0] and rank[1]<=best[1] and rank!=best and safe(src(i)[0],t[0],f)):
     chosen=t;best=rank
   if best==(0,0):break
 print(i,b,*start,'>',*best)
 return chosen
if __name__=='__main__':
 d={}
 for i in arches:
  s=1 if i in [2213,2232,2400,2395] else -1
  m=src(i)
  bones=[int(row[1]) for row in pending if int(row[3])==i]
  if not bones:bones=sorted(j for j in touched(i,m) if j<130)
  print('arch',i,bones)
  for b in bones:m=trial(i,b,m,s)
  if not np.array_equal(m[0],src(i)[0]):d[i]=m
  cache('arch14',d)
 for i,b,s in [(2129,798,1),(2129,154,1),(2128,154,1),(2121,155,-1)]:
  m=trial(i,b,d.get(i,src(i)),s,True)
  if not np.array_equal(m[0],src(i)[0]):d[i]=m
 cache('fit14',d)
