from base1412 import *
from scipy.sparse import eye
from scipy.sparse.linalg import spsolve
# Fit a displacement along the surface, penalizing high gradients on skinny triangles.
def smooth(v,f,w,scale=.09):
 ix=np.flatnonzero(w>0)
 if not len(ix):return w
 ff=f[(w[f]>0).any(1)]
 n=normal(v,ff)
 g=np.cross(n[:,None,:],v[np.roll(ff,-1,1)]-v[np.roll(ff,1,1)])/np.maximum((n*n).sum(1),1e-20)[:,None,None]
 K=coo_matrix(((g@g.transpose(0,2,1)).ravel(),(np.repeat(ff,3),np.tile(ff,(1,3)).ravel())),shape=(len(v),len(v))).tocsr()[ix][:,ix]
 t=w.copy();t[ix]=np.clip(spsolve(eye(len(ix))+scale**2*K,w[ix]),0,1)
 return t
def blend(r):
 t=np.clip(1-r,0,1)
 return t*t*(3-2*t)
def local(v,f,p,r):
 return smooth(v,f,blend(cKDTree(p).query(v)[0]/r))
def menu(i,m,w,dirs,target=None,protect=()):
 v,f=m;ff=f[w[f].max(1)>0]
 if not len(ff):return
 pts=v[np.unique(ff)]
 ids=set(near(np.array([pts.min(0)-1.6,pts.max(0)+1.6])))-{i}
 o=obj(v,ff);old={j for j in ids if hit(o,ob(j))}
 checks={j:count((v,ff),j) for j in old if j!=target and (protected(i,j) or j in protect)}
 n=normal(v,ff);length=np.linalg.norm(n,axis=1)
 for dr in dirs:
  t=(v+w[:,None]*dr).astype('f').astype(float)
  nn=normal(t,ff);a=np.linalg.norm(nn,axis=1)
  if ((n*nn).sum(1)<.38*length*a).any() or (a<.43*length).any() or (a>2.2*length).any():continue
  o=obj(t,ff)
  if any(hit(o,ob(j)) for j in ids-old):continue
  if any(count((t,ff),j)>c for j,c in checks.items()):continue
  if any(M[j][1]==M[i][1] and not hit(o,ob(j)) for j in old):continue
  yield (t,f),dr
def van(d):
 for i,h in [(1481,-.33),(2327,.29),(1970,-.38),(1480,-.34)]:
  v,f=src(i);best=0
  for width in (3,4.5,2,6):
   w=smooth(v,f,blend((abs(v[:,2]+3)-1.3)/width)*(labels(v,f)==3))
   for t,dr in menu(i,(v,f),w,[[x,h*c,0] for c in [1,.9,.76,.6,.4] if c>best for x in [0,-.07,.07,-.14,.14]]):
    best=dr[1]/h;d[i]=t;print('van',i,width,dr);break
   if best>.99:break
def improve(d,b,i,dirs,rads,protect=()):
 m=d.get(i,src(i));start=risk(m,b);best=start
 for r in rads:
  p=contacts(m,b)
  if not len(p):break
  v,f=m;w=local(v,f,p,r)
  for t,dr in menu(i,(v,f),w,dirs,b,protect):
   rank=risk(t,b)
   if rank<best and rank[1]<=start[1]:
    best=rank;m=t;d[i]=t
    if not sum(best):break
 print(b,i,*start,'>',*best)
if __name__=='__main__':
 d={};van(d);cache('van12',d)
 for row in sorted(todo,key=lambda x: {'肋':0,'掌':1,'胸':2,'顱':3}[x[0][0]]):
  b,i=int(row[1]),int(row[3]);s=np.sign(float(row[5]))
  dirs=directions(b,i,s);protect=[]
  if b<130:
   protect=[525,526,553,554,1176,1177]
   dirs+=[[s*x,y,z] for z in [.08,.04,.02] for x,y in [(0,0),(.05,0),(-.05,0),(0,.05),(0,-.05)]]
  if b in (154,155):
   protect=range(1550,1950)
   dirs=[[-s*x,y,z] for x in [.28,.15,.07,.03] for y in [-.18,-.06,0,.06,.18] for z in [-.2,-.08,0,.08,.2]]
  if b==228:dirs+=[[s*x,0,z] for x in [.04,.08,.12,.16,.22] for z in [-.04,-.02,.02,.04,.1]]
  improve(d,b,i,dirs,[1.2,2.6,4] if b>=200 else [.75,1.4,2.3],protect)
  cache('trial12',d)
