from verify1410 import *
def count(m,j):
 r=fcl.CollisionResult()
 fcl.collide(obj(*m),ob(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r)
 return len(set(c.b1 for c in r.contacts))
def risk(m,j):
 v,f=m;v=v[np.unique(f)];ix=((v>L[j])&(v<H[j])).all(1)
 return (depth(j,v[ix])>0).sum(),count(m,j)
def guard(d):
 for i in list(d):
  if i in [1375,1376,1455,1453,1500,1502,1517,1521]:continue
  v,f=src(i);t=d[i][0];l=labels(v,f);before=touched(i,(v,f));N=normal(v,f)
  avoid=[j for j in before if j<280 or 2825<=j<=2829 or j in (1295,1296,2566,1952)]
  target=[int(r[1]) for r in records if int(r[3])==i]
  if i in (2321,2319):target=[228]
  out=v.copy()
  for c in sorted(np.unique(l[(v!=t).any(1)])):
   k=l==c;ff=f[k[f[:,0]]];local=(v,ff);s=np.sign(np.mean(v[k,0]))
   old={j:risk(local,j) for j in avoid if j in near(v[k])}
   goals=set(old)&set(target)
   if not goals:continue
   w=np.linalg.norm(t-v,axis=1);w/=max(w[k]);delta=t-v
   choices=[delta,delta*.65,delta*.36]
   dirs=[]
   if i in [1480,1481]:dirs=[[s*a,-h,0] for h in [.85,.6,.35] for a in [0,.14,.28,.42]]
   if i in [2326,2327]:dirs=[[s*a,-.45,z] for a in [.3,0] for z in [0,-.2]]
   if i in [2471,2469]:dirs=[[s*a,b,0] for a in [-.14,0,.14,.35,.54] for b in [.4,-.4,.6,-.6,.85,-.85]]
   if i in (2166,2169,2319,2321):
    # Short segments only, distal bifurcation and upper thoracic inlet fixed
    for y in [133,134,135,136,137,138,139,140]:
     for a,z in [(.18,-.12),(.3,0),(0,-.12),(.12,.04),(.08,0),(.25,-.04),(.06,-.025),(.5,-.1)]:
      choices.append(np.clip(1-abs(v[:,1]-y)/2,0,1)[:,None]*[a*s,0,z])
   choices.extend(w[:,None]*dr for dr in dirs)
   val=sum(old[j][0] for j in goals);best=val;label=-1
   for n,shift in enumerate(choices):
    q=out.copy();q[k]=(v[k]+shift[k]).astype('f')
    if np.any((normal(q,ff)*normal(v,ff)).sum(1)<=0):continue
    m=q,ff
    if any(count(m,j)>a[1] for j,a in old.items()):continue
    new={j:risk(m,j)[0] for j in old}
    if any(new[j]>old[j][0] for j in old):continue
    score=sum(new[j] for j in goals)
    if score>=best:continue
    changed=ff[(q[ff]!=v[ff]).any((1,2))]
    if not len(changed):continue
    o=obj(q,changed)
    if any(hit(o,ob(j)) for j in near(q[changed].reshape(-1,3)) if j!=i and j not in before):continue
    if any(M[j][1]==M[i][1] and not hit(obj(q,f),ob(j)) for j in before):continue
    best=score;chosen=q;label=n
    if best==0 and not any(count(m,j) for j in goals):break
   print('component',i,c,val,best,label,flush=True)
   if best<val:out=chosen
  if np.array_equal(out,v):del d[i]
  else:d[i]=out,f
 return d
if __name__=='__main__':
 d=guard(read_cache('further10'))
 cache('guard10c',d)
