from fit1410 import *

def further(d):
 for i,s in [(1481,1),(1480,-1)]:
  v,f=d[i];l=labels(v,f)
  old=touched(i,src(i))
  for c in [3,0,1,2,4,5,6,7]:
   # Blend along the rib, preserve proximal and terminal contacts
   a=(l==c);w=np.clip((abs(v[:,0])-4)/4,0,1)*a
   if c==3:w*=np.clip((6-v[:,2])/5,0,1)
   for h in [.58,.48,.36]:
    t=v.copy();t[:,1]-=w*h;t=t.astype('f').astype(float)
    ff=f[a[f[:,0]]]
    if np.any((normal(t,ff)*normal(src(i)[0],ff)).sum(1)<=0):continue
    p=obj(t,ff)
    if any(hit(p,ob(j)) for j in near(t[a]) if j!=i and j not in old):continue
    if any(hit(p,ob(j)) and not hit(obj(v,ff),ob(j)) for j in old if j<280):continue
    print('drop',i,c,h);v=t;break
  d[i]=v,f
 for i,s in [(2319,1),(2321,-1),(1521,1),(1517,-1),(1376,1),(1375,-1),(1455,1),(1453,-1),(1502,1),(1500,-1)]:
  v,f=src(i);old=touched(i,(v,f));x,y,z=v.T
  if i>2300:w=np.interp(y,[132.69,134,138,141],[0,1,1,0]);dirs1=[[s,0,-.3],[s,0,0],[0,0,-1]];steps=[.32,.19,.12,.065]
  elif i>1510:w=np.interp(y,[10,13,15,19],[0,1,1,0]);dirs1=[[s,0,z] for z in [.5,1,1.5,0,-.5]]+[[0,0,1]];steps=[.48,.33,.23,.13,.06]
  elif i<1400:w=np.interp(y,[152,152.43,152.89,153.16],[0,1,1,0]);dirs1=[[s,0,z] for z in [-.25,-.65,0]];steps=[.23,.15,.09,.04]
  elif i<1480:w=np.interp(y,[90,90.5,91,91.55],[0,1,1,0])*np.clip((26.22-abs(x))/.45,0,1);dirs1=[[a*s,0,1] for a in [0,.5,1]];steps=[.15,.1,.06,.03]
  else:w=np.interp(y,[85.82,86.32,86.9,87.45],[0,1,1,0]);dirs1=[[s,0,0],[s,0,-.35]];steps=[.32,.21,.12,.05]
  test=228 if i>2300 else (62 if s==1 else 63) if i>1510 else None
  score=scan(test,i,(v,f))[2] if test else 0
  for dr in dirs1:
   for h in steps:
    t=(v+w[:,None]*np.array(dr)*h).astype('f').astype(float)
    if np.any((normal(t,f)*normal(v,f)).sum(1)<=0):continue
    n=touched(i,(t,f))
    if n-old or any(M[j][1]==M[i][1] for j in old-n):continue
    rank=scan(test,i,(t,f))[2] if test else -h
    if rank<score:score=rank;d[i]=t,f;print(i,h,dr,rank,old-n)
    if not test:break
   if not test and i in d:break
 return d
if __name__=='__main__':
 d=further(read_cache('fits10'))
 cache('further10',d)
