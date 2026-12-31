"""Rebuild the local candidate and test isolated dependency groups against the original detail atlas."""
from rebuild import *
from functools import lru_cache
def data(k):return json.load(open(k+'.json'))
raw=[(n,k,v.astype('f').astype(float),f) for n,k,v,f in read('detail.bin')]
mesh={};hist={}
for key,ver in zip('candidate candidate8 candidate11 candidate12 patch13 outlet143 local146 neuro147 merged148 trial149 update1410 update1411 update1412 update1413 update1414 update1420'.split(),'7 8 11 12 12.2 14.3 14.6 14.7 14.8 14.9 14.10 14.11 14.12 14.13 14.14 14.20'.split()):
 d=data(key)
 for k,val in (d if key=='patch13' else d['5'] if key=='outlet143' else d.get('meshes',d.get('edits'))).items():
  i=int(k);hist.setdefault(i,[]).append(ver)
  if ver in ('7','12.2','14.3'):continue
  v,f=mesh.get(i,raw[i][2:])
  if 'edits' in d:
   a=np.reshape(val,(-1,4));v=v.copy();v[a[:,0].astype(int)]=a[:,1:]
  elif ver=='11':v=val
  else:v,f=val
  mesh[i]=(np.asarray(v,dtype='f').reshape(-1,3).astype(float),np.reshape(f,(-1,3)))
@lru_cache(None)
def orig(i):return obj(*raw[i][2:])
def pairs(ids,changed):
 m={i:mesh[i] for i in ids} if changed else {}
 lo,hi=[np.array([fn(m.get(i,r[2:])[0],0) for i,r in enumerate(raw)]) for fn in (np.min,np.max)]
 objects={i:obj(*a) for i,a in m.items()}
 def get(i):return objects[i] if i in objects else orig(i)
 out={}
 for i in sorted(ids):
  for j in np.where(((lo<=hi[i])&(hi>=lo[i])).all(1))[0].tolist():
   if j in ids and j<=i:continue
   res=fcl.CollisionResult()
   if fcl.collide(get(i),get(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),res):
    out[tuple(sorted([i,j]))]=[len(set(c.b1 for c in res.contacts)),res.contacts[0].pos.tolist()]
 return out
groups={'肩後血管':[2245,2242,2410,2406],'踝後動脈':[2289,2287],'足部':[2469,2471,1521,1517],'胸橫肌':[1295,1296],'踝部神經':[1538,1541,1542,1531,1534,1535],'胸壁':[1480,1481,1969,1970,2326,2327],'迷走神經':[1375,1376],'尺神經':[1455,1475,1453,1469]}
def check(ids):
 a=pairs(ids,False);b=pairs(ids,True)
 print(ids,'new',b.keys()-a.keys(),'lost',a.keys()-b.keys(),'inc',[(k,b[k][0]-a[k][0]) for k in a.keys()&b.keys() if b[k][0]>a[k][0]][:6])
 return a,b
if __name__=='__main__':
 for ids in groups.values():check(ids)
