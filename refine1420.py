from base1420 import *
def refine20(i):
 v,f=src(i);s=1 if i in (2128,2129) else -1
 bones=[141,154 if s>0 else 155];base=touched(i,(v,f));old={j:count((v,f),j) for j in base}
 u=v.copy()
 # Target small patches around transitions across each plate.
 for b in bones:
  pts=contacts((u,f),b)
  if not len(pts):continue
  for p in pts[np.linspace(0,len(pts)-1,min(9,len(pts))).astype(int)]:
   best=risk((u,f),b)[0];chosen=u
   for radius in [.55,1.2]:
    w=local(u,f,[p],radius)
    for h in (.14,.07,.035):
     for dz in [-1,-.25]:
      t=(u+w[:,None]*[-s*h,0,h*dz]).astype('f').astype(float)
      if not safe(v,t,f) or np.max(np.linalg.norm(t-v,axis=1))>.65:continue
      o=obj(t,f)
      if any(meshcount(o,j)>old[j] for j in bones):continue
      if any(meshcount(o,j)>old[j] for j in base if j not in bones):continue
      if any(hit(o,ob(j)) for j in set(near(t))-base-{i}):continue
      if any(not hit(o,ob(j)) for j in base if M[j][1]==M[i][1]):continue
      val=risk((t,f),b)[0]
      if val<best and all(risk((t,f),j)[0]<=risk((u,f),j)[0] for j in base if j<280):
       best=val;chosen=t
   u=chosen
 print(i,profile(i,(v,f)),profile(i,(u,f)),flush=True)
 return u,f
if __name__=='__main__':
 d={}
 for i in [2128,2121,2129,2122]:
  d[i]=refine20(i);cache('extra20',d)
