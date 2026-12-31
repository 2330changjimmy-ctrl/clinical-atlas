"""V14.15 regional profiles, using the published V14.14 geometry."""
from base1414 import *
from functools import lru_cache
for k,delta in json.load(open('update1414.json'))['edits'].items():
 i=int(k);v,f=src(i);v=v.copy();a=np.array(delta).reshape(-1,4);v[a[:,0].astype(int)]=a[:,1:]
 initial[i]=(v,f);L[i]=v.min(0);H[i]=v.max(0)
ob.cache_clear()
rows=[]
from joint1413 import safe
def centre(i,v,f,y):
 a=section(v[:,[1,0,2]],f,y)
 if len(a):return (a[:,1:].min(0)+a[:,1:].max(0))/2
def meshcount(o,j):
 r=fcl.CollisionResult()
 fcl.collide(o,ob(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r)
 return len(set(c.b1 for c in r.contacts))
def profile(i,m):
 v,f=m;left=i in (2232,2128,2129,1376,2166);s=1 if left else -1
 if i in (1376,1375):
  out=[]
  for y in np.arange(149.013,157,.125):
   k=round(y,4)
   if (i,k) not in reference:reference[i,k]=[centre(b,*src(b),y) for b in ((1967,2359) if left else (1964,2358))]
   a,b=reference[i,k];p=centre(i,v,f,y)
   if a is None or b is None or p is None:continue
   x,z=p;lo,hi=sorted([a[0],b[0]])
   out.append((lo<x<hi and z<min(a[1],b[1]),max(lo-x,x-hi,0)+max(z-min(a[1],b[1]),0)))
  return [len(out)-sum(int(r[0]) for r in out),round(sum(r[1] for r in out),4)]
 if i in (2232,2229):
  pts=[]
  for r in palm[i]:
   x,y,old,z0,z1=r;cuts=list(contours(v[:,[1,2,0]],f,x))
   if not cuts:continue
   q=min([p.mean(0) for p,loop in cuts],key=lambda p:abs(p[0]-y))
   pts.append(q[1])
  return [sum(z<r[3] for z,r in zip(pts,palm[i])),sum(z<=r[4] for z,r in zip(pts,palm[i])),round(sum(max(r[4]-z,0) for z,r in zip(pts,palm[i])),4)]
 return [int(risk(m,b)[0]) for b in ([228] if i in (2166,2169) else [141,154 if left else 155])]
reference={}
palm={i:[list(map(float,[r[3],r[5],r[6],r[8],r[9]])) for r in list(csv.reader(open('arches1414.csv',encoding='utf-8-sig')))[1:] if r[0]=='14.14' and int(r[1])==i and r[7]=='1' and r[8]] for i in (2232,2229)}
def propose(i):
 v,f=src(i);s=1 if i in (2232,2128,2129,1376,2166) else -1
 x,y,z=v.T
 if i in (2232,2229):
  for cx in [27.5,26,29,28.5,27,30,25.8]:
   for band in [2.8,1.4,.85]:
    w=np.maximum(0,1-((s*x-cx)/band)**2-((y-86.1)/2.4)**2)**2
    for h in [1.4,.85,.45,.25,.12,.06]:
     yield w[:,None]*[0,0,h]
 elif i in (1375,1376):
  for cy in [154.8,150,153.9,155.7,149.6,152.6]:
   for width in [3,1.9]:
    w=np.maximum(0,1-((y-cy)/width)**2)**2
    for h in [.65,.45,.3,.2,.1]:
     for dz in [-.8,-.35,0,-1.5]:
      yield w[:,None]*[s*h,0,dz*h]
 elif i in (2166,2169):
  for cy in [133.6,132.5,134.5,135.8]:
   for width in [3.6,2]:
    w=np.maximum(0,1-((y-cy)/width)**2)**2
    for h in [.7,.45,.3,.15,.08]:
     for dx in [1.5,1,.5,0,2]:
      yield w[:,None]*[s*h*dx,0,-h]
 else:
  for p in [[5.8,172,4],[5.7,170.6,3.7],[5.4,173,5],[4,173,6.7],[3,172,7],[6.2,171.8,3.45]]:
   for width in [3.5,1.8,1]:
    w=np.maximum(0,1-np.sum(((v-np.array(p)*[s,1,1])/width)**2,axis=1))**2
    for h in [.55,.32,.18,.1,.05]:
     for dz in [-.6,-1.3,0]:
      yield w[:,None]*[-s*h,-h*.15,h*dz]
def solve(i):
 v,f=src(i);t=v.copy();base=touched(i,(v,f));o=obj(v,f)
 old={j:meshcount(o,j) for j in base}
 shell={j for j in base if j<280}
 priority=shell|({1295,1296,2826,2828,2829} & base)
 affected=set()
 for delta in propose(i):affected.update(np.where(np.any(delta!=0,1))[0])
 sel=np.isin(f,list(affected)).any(1);ff=f[sel];fix=f[~sel]
 fixed=touched(i,(v,fix)) if len(fix) else set()
 must={j for j in base-fixed if M[i][1]==M[j][1]}
 def score(t):
  if i in (2232,2229):return (-float((t[:,2]-v[:,2]).sum()),)
  a=profile(i,(t,f))
  return (sum(a),) if i not in (1375,1376) else tuple(a)
 print('start',i,profile(i,(v,f)),flush=True)
 for step in range(3):
  best=score(t);chosen=None
  for delta in propose(i):
   u=(t+delta).astype('f').astype(float)
   if np.max(np.linalg.norm(u-v,axis=1))>1.55 or not safe(v,u,ff):continue
   q=obj(u,ff);pts=u[np.unique(ff)]
   if any(hit(q,ob(j)) for j in set(near(pts))-base-{i}) or any(not hit(q,ob(j)) for j in must):continue
   m=obj(u,f)
   if any(meshcount(m,j)>old[j] for j in priority):continue
   rank=score(u)
   if rank>=best:continue
   if any(risk((u,f),j)[0]>risk((v,f),j)[0] for j in shell):continue
   if any(meshcount(m,j)>old[j]+(0 if 1350<=j<1950 or j>=2600 else 3) for j in base-priority):continue
   best=rank;chosen=u
  if chosen is None:break
  t=chosen
  print('trial',i,step,profile(i,(t,f)),np.max(np.linalg.norm(t-v,axis=1)),flush=True)
 return t,f
if __name__=='__main__':
 d={}
 for i in [2232,2229,2128,2121,2129,2122,1376,1375,2166,2169]:
  m=solve(i)
  if not np.array_equal(m[0],src(i)[0]):d[i]=m
  cache('batch20',d)
