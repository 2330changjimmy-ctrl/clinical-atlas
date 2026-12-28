"""Generate an opt-in, atlas-specific geometry candidate. No source mesh is overwritten."""
from audit import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.interpolate import PchipInterpolator
from pathlib import Path
import itertools
def labels(v,f):
 return connected_components(coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,1).ravel())),shape=(len(v),len(v))),directed=False)[1]
def refine(v,f):
 # Intersect each triangle with parallel planes, sharing vertices on every cut edge.
 vs=list(v);fs=[];lookup={}
 def part(a,b,c):
  x,y,z=[abs(vs[j][0]) for j in [a,b,c]]
  lo=min(x,y,z);hi=max(x,y,z)
  t=(np.floor(lo*6+1e-7)+1)/6
  if t>=hi-1e-7:fs.append([a,b,c]);return
  for _ in range(3):
   if (x-t)*(y-t)<-1e-12:break
   a,b,c=b,c,a;x,y,z=y,z,x
  key=(min(a,b),max(a,b),t)
  if key not in lookup:lookup[key]=len(vs);vs.append(vs[a]+(vs[b]-vs[a])*((t-x)/(y-x)))
  m=lookup[key];part(a,m,c);part(m,b,c)
 for a,b,c in f:part(a,b,c)
 return np.array(vs),np.array(fs)
def deform(M):
 # X distance to midline, followed by displacement along Y and Z (atlas units).
 paths=[
 [[2.55,0,0],[3,-.55,.18],[3.5,-1.05,.75],[4,-1.12,1.17],[4.5,-.8,1.32],[5,-.4,1.24],[5.6,0,1.04],[6.1,0,1.04],[7,0,.82],[8,0,.42],[8.9,0,0]],
 [[2,0,0],[2.5,-.15,.13],[3,-.46,.26],[3.5,-.52,.76],[4,-.48,1.24],[4.5,-.34,1.4],[5,-.15,1.28],[5.6,0,1.04],[6.1,0,1.04]],
 [[2,0,0],[2.5,0,.025],[2.9,0,.26],[3.25,0,1.02],[3.5,0,1.43],[4,0,2.01],[4.5,0,2.45],[5,0,2.56],[5.35,0,2.38],[5.7,0,2.38],[6.2,0,2.12],[7,0,1.44],[8,0,.67],[8.65,0,0]],
 [[2,0,0],[2.5,.1,.18],[3,.22,.53],[3.5,.41,1.39],[4,.38,1.84],[4.5,.29,1.92],[5,.16,1.67],[5.6,0,1.15],[6.1,0,1.15],[7,0,.6],[8,0,.25],[8.6,0,0]],
 [[1.54,0,0],[2,0,.15],[2.5,-.31,.62],[2.74,-.38,1.12],[3,-.19,1.33],[3.5,.18,1.86],[4,.04,2.31],[4.5,0,2.33],[5,0,2.14],[5.6,0,1.15],[6.1,0,1.15]]]
 def shift(k,x):
  a=np.array(paths[k]);return PchipInterpolator(a[:,0],a[:,1:])(x.clip(a[0,0],a[-1,0]))
 out={}
 for root,s,m,l,ds,lt,ss,sc in [(1401,1387,1393,1397,1406,1407,1408,1409),(1400,1385,1390,1396,1402,1403,1404,1405)]:
  for i,k in [(root,-1),(s,0),(m,2),(l,3),(lt,0),(ss,0),(sc,0)]:
   v,f=M[i][2:]
   if i==root:
    v,f=refine(v,f);M[i]=(*M[i][:2],v,f)
   p=v.copy();x=abs(v[:,0]);y=v[:,1]
   if i==root:
    g=labels(v,f)
    assert g.max()==6
    for j in range(5):p[g==j,1:]+=shift(j,x[g==j])
   elif i in [ds,lt,ss,sc]:
    w=np.clip((y-(153.5 if i in [ds,lt] else 150))/2,0,1)
    if i==lt:w=np.clip((y-155.5)/.3,0,1)
    p[:,1:]+=shift(k,x)*w[:,None]
    if i==sc:p[:,2]+=.72*np.maximum(0,1-abs(y-151.48)/1.4)
   else:p[:,1:]+=shift(k,x)
   out[i]=p.round(5)
  for i in ([1394,1399,1388,1968,2240,2413,2412] if root==1401 else [1391,1557,1386,1965,2243,2414,2408]):
   v,f=M[i][2:]
   if i not in [1388,1386]:
    v,f=refine(v,f);M[i]=(*M[i][:2],v,f)
   p=v.copy();x=abs(v[:,0]);w=np.sign(v[:,0])
   if i in [1391,1394,1399,1557]:
    p[:,1]-=.46*np.maximum(0,1-abs(x-10.05)/1.02)
   elif i in [1388,1386]:
    p+=np.clip((9.6-x)/.3,0,1)[:,None]*np.array([.018*w[0],.025,.08])
   else:
    artery=i in [1968,1965,2240,2243]
    table=np.array(([[4.3,0,0],[4.85,.18,-.07 if root==1401 else .04],[5.4,.19,.05 if root==1401 else .17],[6,.15,.16],[7,.38,.22],[7.42,.32,.14],[7.75,.04,0],[8.2,0,0],[9,-.16,-.1],[9.5,-.12,.04],[10,0,.12],[10.6,0,0]] if artery else [[4,0,0],[5,.28,.35],[5.7,.37,.35],[6.7,.29,.31],[7.35,.28,.27],[7.8,-.1,.1],[8.1,-.27,-.08],[8.6,-.43,-.02],[9.1,-.27,.16],[9.7,-.09,.26],[11,.02,.24],[12.5,0,0]]))
    p[:,1:]+=PchipInterpolator(table[:,0],table[:,1:])(x.clip(table[0,0],table[-1,0]))
   out[i]=p.round(5)
 return out
def distance(a,b):
 r=fcl.DistanceResult();d=fcl.distance(a,b,fcl.DistanceRequest(),r);return max(d,0.)
def evaluate(base):
 M=base.copy();out=deform(M)
 for i,v in out.items(): M[i]=(*M[i][:2],v.astype('f').astype(float),M[i][3])
 old={tuple(p[:2]):p for p in json.load(open('detailHits.json'))}
 new={};cache={};before={}
 def body(i):
  if i not in cache:cache[i]=obj(*M[i][2:])
  return cache[i]
 def prior(i):
  if i not in before:before[i]=obj(*base[i][2:]) if i in out else body(i)
  return before[i]
 L=np.array([v.min(0) for _,_,v,f in M]);H=np.array([v.max(0) for _,_,v,f in M])
 for i in out:
  for j in np.where(((L<=H[i])&(H>=L[i])).all(1))[0].tolist():
   if i==j or (j in out and i<j):continue
   a,b=sorted((i,j),reverse=True)
   res=fcl.CollisionResult()
   if fcl.collide(body(a),body(b),fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),res)>0:
    new[a,b]=[a,b,*np.round(res.contacts[0].pos,4)]
 delta=[['ID1','ID2','結構一','結構二','相交變化']]
 for a,b in sorted(set(new)|set(old)):
  if not (a in out or b in out):continue
  if ((a,b) in old)!=((a,b) in new):delta.append([a,b,M[a][0],M[b][0],'新增' if (a,b) in new else '消除'])
 def save(file,table):
  with open(file+'.csv','w',encoding='utf-8-sig',newline='') as fh:csv.writer(fh).writerows(table)
 save('changes7',delta)
 checks=[['側別','類別','結構一','結構二','原版最短距離 mm','試版最短距離 mm','試版表面相交']]
 for side,root,trunks,divs,art,ax,vein,av,rib,cl,sc,sub in [('左',1401,[1387,1393,1397],[1389,1388,1394,1395,1398,1399],1968,2240,2413,2412,216,130,[740,742,744],1293),('右',1400,[1385,1390,1396],[1555,1386,1391,1392,1556,1557],1965,2243,2414,2408,217,131,[741,743,745],1294)]:
  def record(kind,a,b,name=None,q=None,p=None):
   q=q if q is not None else body(a);p=p if p is not None else prior(a)
   checks.append([side,kind,name or M[a][0],M[b][0],round(distance(p,prior(b))*1710.5/180,4),round(distance(q,body(b))*1710.5/180,4),int(hit(q,body(b)))])
  def parts(m):
   v,f=m[root][2:];g=labels(v,f);return [obj(v,f[g[f[:,0]]==k]) for k in range(7)]
  initial,now=parts(base),parts(M)
  for k in range(7):
   name='根片段 '+str(k+1)
   if k<5:record('根幹接續',root,trunks[[0,0,1,2,2][k]],name,now[k],initial[k])
   for j in sc+[rib,cl,art,vein,2164 if side=='左' else 2162]:record('主段通道' if k<5 else '未辨明片段',root,j,name,now[k],initial[k])
  for k,i in enumerate(divs):record('幹分支接續',trunks[k//2],i)
  for a,b in [(art,ax),(vein,av)]:record('血管接續',a,b)
  for i in trunks+divs+[art,vein,ax,av]:
   for j in sc+[rib,cl,sub,221 if side=='左' else 220]:record('周圍組織',i,j)
  for i in [art,ax]:
   for j in [vein,av]:record('動靜脈',i,j)
  for i in sc:
   for j in [rib,253,254,255,256,257]:record('肌肉骨面',i,j)
 save('checks7',checks)
 components=[['ID','結構','原版連通片數','試版連通片數']]
 for i,(n,k,v,f) in enumerate(M):
  a=int(labels(v,f).max()+1)
  components.append([i,n,int(labels(*base[i][2:]).max()+1) if i in out else a,a])
 save('components7',components)
 patch={i:[M[i][2].ravel().tolist(),M[i][3].ravel().tolist()] for i in out}
 for i in patch:patch[i][0]=out[i].ravel().tolist()
 json.dump({'meshes':patch,'hits':list(new.values())},open('candidate.json','w'),separators=(',',':'))
 print('changes',len(delta)-1,'checks',len(checks)-1)
if __name__=='__main__':
 evaluate(list(read('detail.bin')))
