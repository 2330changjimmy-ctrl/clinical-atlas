from base1413 import *
def metric(a,b):
 r=fcl.CollisionResult()
 fcl.collide(a,b,fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r)
 return len({c.b1 for c in r.contacts})
def safe(v,t,f):
 n=normal(v,f);u=normal(t,f);a=np.linalg.norm(n,axis=1);b=np.linalg.norm(u,axis=1)
 return not ((b<a*.5)|(b>1.9*a)|((n*u).sum(1)<.5*a*b)).any()
def joint(d,i,b,partners,p,radius,dirs):
 group={i:1,**partners};base={};origins={};bounds={};weights={};before={}
 for k,factor in group.items():
  v,f=d.get(k,src(k));w=local(v,f,p,radius)*factor
  ff=f[w[f].max(1)>1e-9]
  if not len(ff):continue
  base[k]=(v,f,ff);weights[k]=w
  pts=v[np.unique(ff)]
  ids=set(near(np.array([pts.min(0)-1,pts.max(0)+1])))-set(group)
  o=obj(v,ff);origins[k]=obj(v,f)
  bounds[k]=ids;before[k]={j:metric(o,ob(j))for j in ids if hit(o,ob(j))}
 if i not in base:return
 # Explicitly compare all moving pairs. Stationary partners are still obstacles.
 for k,(v,f,ff) in base.items():
  for j in group.keys()-base.keys():
   bounds[k].add(j)
   if hit(obj(v,ff),ob(j)):before[k][j]=metric(obj(v,ff),ob(j))
 related={(a,c):metric(origins[a],origins[c]) for a,c in itertools.combinations(base,2)}
 start=best=risk(base[i][:2],b);out={}
 for dr in dirs:
  q={};valid=True
  for k,(v,f,ff) in base.items():
   t=(v+weights[k][:,None]*dr).astype('f').astype(float)
   if not safe(v,t,ff):valid=False;break
   if k==i:
    rank=risk((t,f),b)
    if rank>=best or rank[1]>start[1]:valid=False;break
   o=obj(t,ff)
   if any(hit(o,ob(j))for j in bounds[k]-before[k].keys()):valid=False;break
   for j,old in before[k].items():
    if j==b and k==i:continue
    new=metric(o,ob(j))
    if (not new and M[j][1]==M[k][1]) or (new>old and (j<700 or 1100<=j<1350 or 1580<=j<1950 or j>=2800 or j in [1952,2566,2229,2232])):valid=False;break
   if not valid:break
   q[k]=t,f
  if not valid:continue
  oq={k:obj(*m) for k,m in q.items()}
  for (a,c),old in related.items():
   new=metric(oq[a],oq[c])
   if new>old or (old and not new and M[a][1]==M[c][1]):valid=False;break
  if valid:
   best=rank;out=q
   if not sum(best):break
 if out:
  d.update(out);print('accepted',i,b,list(out),*start,'>',*best)
if __name__=='__main__':
 d={}
 for row in sorted(pending,key=lambda x:'肋掌胸顱'.index(x[0][0])):
  b,i=int(row[1]),int(row[3]);s=np.sign(float(row[5]));left=s>0
  if 200<=b<228:continue
  if b<130:
   team={k:.7 for k in ([2213,2232,2395,2400] if left else [2212,2229,2393,2399]) if k!=i}
   team.update({k:.28 for k in ([505,525,553,1142,1154,1248] if left else [506,526,554,1143,1155,1249])})
   dirs=[[s*x,y,h] for h in [.28,.18,.10,.06,.035] for x,y in [(0,0),(.07,0),(-.07,0),(0,-.08),(0,.08)]]
   radii=[.85,1.5]
  elif b==228:
   team={1295 if left else 1296:.65,2319 if left else 2321:.7}
   dirs=[[s*x,0,z]for x in [.5,.34,.18,.1,.05,0]for z in [-.45,-.25,-.14,-.08,-.035,0]]
   radii=[1.9,3.4,5]
  else:
   team={};dirs=[[-s*x,y,z]for x in [.1,.05,.025,.01]for y in [-.07,0,.07]for z in [-.06,0,.06]]
   radii=[.55,.95,1.7]
  print('check',b,i)
  for radius in radii:
   v,f=d.get(i,src(i));ix=clusters(b,i,(v,f))
   if not ix:break
   joint(d,i,b,team,v[ix[0]],radius,dirs)
  cache('joint13',d)
