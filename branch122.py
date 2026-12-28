from audit import *
from functools import lru_cache
import continuity12 as c
c.start(list(read('detail.bin')))
M=c.M
N=M.copy()
for i,(v,f) in json.load(open('candidate12.json'))['meshes'].items():
 i=int(i);N[i]=(*M[i][:2],np.array(v,'f').astype(float).reshape(-1,3),np.array(f).reshape(-1,3))
@lru_cache(None)
def ob(t,i):
 v,f=(M,N)[t][i][2:];return obj(v.astype('f').astype(float),f)
scale=1710.5/180
def test(t,i,j):
 a,b=ob(t,i),ob(t,j)
 r=fcl.CollisionResult()
 if fcl.collide(a,b,fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r):
  return 0,np.array([p.pos for p in r.contacts])
 r=fcl.DistanceResult();d=fcl.distance(a,b,fcl.DistanceRequest(enable_nearest_points=True),r)
 return d*scale,np.array(r.nearest_points)
pairs=[tuple(map(int,r[:2])) for r in csv.reader(open('changes12.csv',encoding='utf-8-sig')) if r[-1]=='待查']
from scipy.interpolate import PchipInterpolator
from pathlib import Path
def tube(points,r):
 p=np.array(points);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 x=PchipInterpolator(u,p,axis=0)(np.unique(np.r_[u,np.linspace(0,u[-1],int(u[-1]*30)+2)]))
 v=[];f=[];a=np.eye(3)[np.argmin(abs(x[1]-x[0]))]
 for j,w in enumerate(np.gradient(x,axis=0)):
  b=np.cross(w,a);b/=np.linalg.norm(b);a=np.cross(b,w);a/=np.linalg.norm(a)
  for k,t in enumerate(np.arange(12)*np.pi/6):
   v.append(x[j]+r*(a*np.cos(t)+b*np.sin(t)))
   if j:
    h=12*j+k;l=12*j+(k+1)%12;f.extend([[h-12,l-12,h],[l-12,l,h]])
 return np.array(v,'f').astype(float),np.array(f)
L=np.array([m[2].min(0) for m in N]);U=np.array([m[2].max(0) for m in N])
def hits(v,f):
 a=obj(v,f)
 return {int(j) for j in np.where(((L<=v.max(0))&(U>=v.min(0))).all(1))[0] if hit(a,ob(1,int(j)))}
def ix(s,amp=.39):
 i=1373+(s>0);v,f=N[i][2:];v=v.copy();lab=c.labels(v,f)
 t=lab==lab[np.argmin(np.linalg.norm(v-[3.8*s,158.4,.23],axis=1))]
 v[t,0]+=s*amp*np.exp(-((v[t,2]-.43)/.58)**2)*np.clip((159.7-v[t,1])/.6,0,1)
 return v,f
def reflect(p,s):return np.array(p)*[s,1,1]
def mesh(i):return c.tr.Trimesh(*N[i][2:],process=False)
def half(i,y,up):
 m=mesh(i).slice_plane([0,y,0],[0,1 if up else -1,0])
 return np.array(m.vertices,'f').astype(float),np.array(m.faces)
def side(i,s):
 if s<0:return i
 return [m[0] for m in N].index(N[i][0][:-1]+'l')
def arm(s):
 g=lambda i:side(i,s)
 P=lambda p,r:tube(reflect(p,s),r)
 h=145.22
 uv,uf=half(g(1459),h,True);a=np.mean(uv[np.isclose(uv[:,1],h,atol=1e-5,rtol=0)],0)*[s,1,1]
 mv,mf=half(g(1470),143.95,False);b=np.mean(mv[np.isclose(mv[:,1],143.95,atol=1e-5,rtol=0)],0)*[s,1,1]
 l=[13.85,145.25,-.81];join=[14.31,144.55,-.54]
 uv[:,0]-=s*.08*np.exp(-((uv[:,1]-146.68)/.3)**2)*np.clip((147.08-uv[:,1])/.15,0,1)*np.clip((uv[:,1]-145.5)/.2,0,1)
 H={'外側束':P([[11.56,147.32,-1.54],[12.46,146.63,-1.35],[13.17,146.05,-1.4],l],.106),
 '內側束':(uv,uf),'尺神經':half(g(1459),h,False),
 '外側根':P([l,[14.08,144.87,-.66],join],.074),
 '內側根':P([[12.44,145.30,-.76],[12.99,145.04,-.65],[13.5,144.9,-.56],[14.365,144.51,-.58]],.044),
 '正中神經近段':P([join,[14.62,144.25,-1],b],.103),'正中神經遠段':(mv,mf)}
 H['外側根'][0][:12]=H['外側束'][0][-12:]
 return H
def sural(s):
 i=side(1489,s);j=side(1491,s)
 v,f=N[i][2:];w,g=N[j][2:]
 a,b=[min(c.boundary(t),key=lambda h:abs(z[h,1].mean()-43)) for z,t in [(v,f),(w,g)]]
 assert len(a)==4 and len(b)==12
 links={x:y for tri in g for x,y in zip(tri,np.roll(tri,-1)) if x in b and y in b}
 nearest={x:min(b,key=lambda y:np.linalg.norm(w[y]-v[x])) for x in a}
 out=list(v);faces=[];lut={y:x for x,y in nearest.items()}
 assert len(lut)==4
 for y in b:
  if y not in lut:lut[y]=len(out);out.append(w[y])
  else:out[lut[y]]=w[y]
 for tri in f:
  if sum(x in a for x in tri)<2:faces.append(tri);continue
  z,x,y=np.roll(tri,-next(k for k,t in enumerate(tri) if t not in a))
  t=nearest[y];n=0
  while t!=nearest[x]:
   faces.append([z,lut[links[t]],lut[t]]);t=links[t];n+=1
   assert n<=6
 assert len(faces)==len(f)+8
 return np.array(out,'f').astype(float),np.array(faces)
def lower(s):
 v,f=N[side(1557,s)][2:];v=v.copy()
 v[:,2]+=.20*np.clip((v[:,1]-147.35)/.4,0,1)*np.clip((148.8-v[:,1])/.5,0,1)
 return v,f
def branch(s):
 return tube(reflect([[3.89,159,-.093],[3.95,158.5,-.21],[3.94,157.85,-.28],[3.82,157.45,-.28]],s),.018)
def dist(a,b):
 x,y=obj(*a),obj(*b)
 return 0 if hit(x,y) else fcl.distance(x,y)*scale
def edges(m):
 v,f=m
 return {tuple(sorted((tuple(v[i]),tuple(v[j])))) for i,j in zip(f.ravel(),np.roll(f,1,1).ravel())}
def section(m,y):
 v,f=m
 a,b=v[f.ravel()],v[np.roll(f,1,1).ravel()]
 t=(a[:,1]>y)!=(b[:,1]>y);a,b=a[t],b[t]
 z=a+(b-a)*((y-a[:,1])/(b[:,1]-a[:,1]))[:,None]
 return (z.min(0)+z.max(0))/2
def main():
 data={};cases=[];rows=[];planes=[];other=[]
 for s,sd in [(-1,'右'),(1,'左')]:
  old={};new={}
  def reg(k,i):
   i=side(i,s) if i!=1964 else (1964 if s<0 else 1967)
   v,f=N[i][2:];old[k]=v.astype('f').astype(float),f
  for k,i in zip('舌咽神經 內頸動脈 外頸動脈 頸總動脈 內頸靜脈 莖突咽肌 上幹 中幹 下幹 上幹前股 中幹前股 下幹前股 上幹後股 中幹後股 下幹後股 後束 腋動脈 腋靜脈 胸小肌 胸外側神經 正中神經 尺神經 腋神經 坐骨神經 脛神經 腓總神經 腓腸內側皮神經 腓腸交通支 腓腸神經'.split(),[1373,2139,2073,1964,2358,737,1385,1390,1396,1555,1391,1556,1386,1392,1557,1411,2243,2408,1290,1414,1470,1459,1410,1530,1531,1536,1491,1490,1489]):reg(k,i)
  new.update(old);del new['正中神經']
  new.update({'舌咽神經':ix(s,.30),'頸動脈竇支':branch(s),'下幹後股':lower(s),'腓腸神經':sural(s),**arm(s)})
  new={k:(v.astype('f').astype(float),f) for k,(v,f) in new.items()}
  def check(a,b,kind):
   gap=dist(new[a],new[b]);shared=edges(new[a])&edges(new[b])
   before=round(dist(old[a],old[b]),6) if a in old and b in old else '無獨立對應'
   rows.append([sd,a,b,kind,before,round(gap,6),len(shared)])
   if kind=='分離':assert gap>0,(a,b)
   elif kind=='共邊':
    graph=c.nx.Graph(list(shared))
    assert len(shared)>=4 and c.nx.is_connected(graph) and all(d==2 for _,d in graph.degree()),(a,b,len(shared))
   elif kind=='相交':assert gap==0,(a,b,gap)
  check('舌咽神經','外頸動脈','分離');check('頸動脈竇支','舌咽神經','相交')
  check('頸動脈竇支','內頸動脈','分離')
  for h in '上中下':
   for q in ['前股','後股']:
    a=h+'幹'+q
    check(h+'幹',a,'相交')
    check(a,'後束' if q=='後股' else ('內側束' if h=='下' else '外側束'),'共邊' if a=='下幹後股' else '相交')
  check('下幹後股','中幹前股','分離')
  for a in ['外側束','內側束','後束','外側根','內側根','正中神經近段']:
   for b in ['腋動脈','腋靜脈']:check(a,b,'分離')
  for y in [145.6,145.8,146.0,146.2,146.4,146.6]:
   center=section(new['腋動脈'],y)
   for k in ['外側束','內側束','後束']:
    dx,_,dz=(section(new[k],y)-center)*scale
    planes.append([sd,y,k,round(s*dx,4),round(dz,4)])
    assert {'外側束':s*dx>0,'內側束':s*dx<0,'後束':dz<0}[k],planes[-1]
  check('胸外側神經','外側束','相交')
  for h in '外內':
   check(h+'側束',h+'側根','共邊' if h=='外' else '相交')
   check(h+'側根','正中神經近段','相交')
  check('內側束','尺神經','共邊')
  check('正中神經近段','正中神經遠段','相交')
  for k in ['正中神經近段','正中神經遠段','內側根','外側根']:check(k,'後束','分離')
  for a,b in [('脛神經','坐骨神經'),('腓總神經','坐骨神經'),('腓腸內側皮神經','腓腸神經')]:check(a,b,'共邊')
  for a,b in [('脛神經','腓腸內側皮神經'),('腓總神經','腓腸交通支'),('腓腸交通支','腓腸神經')]:check(a,b,'相交')
  for k in ['坐骨神經','腓腸神經']:
   v,f=new[k];lab=c.labels(v,f);main_id=np.bincount(lab).argmax()
   for t in set(lab)-{main_id}:
    d=dist((v,f[lab[f[:,0]]==main_id]),(v,f[lab[f[:,0]]==t]))
    rows.append([sd,k,str(sum(lab==t))+' 頂點片段','量測',round(d,5),round(d,5),0])
  for k,i in [('舌咽神經',1373),('下幹後股',1557),('腓腸神經',1489),('頸動脈竇支',0),('內側束',1459),('外側束',0),('外側根',0),('內側根',0),('正中神經近段',1470)]:
   ref=hits(*old['尺神經' if k=='內側束' else k if k in old else '正中神經']) if i else set()
   target=hits(*new[k]);extra=target-ref
   expected={'外側束':[1414,1391,1555],'內側根':[1459],'腓腸神經':[1491]}.get(k,[])
   assert not extra-{side(j,s) for j in expected},(k,extra)
   other.append([sd,k,','.join(map(str,sorted(extra))),','.join(map(str,sorted(ref-target))) if k not in ['正中神經近段','內側束'] else '僅檢查近段'])
  for n,group in enumerate([old,new]):
   for k,(v,f) in group.items():
    if n and k in old and np.array_equal(v,old[k][0]) and np.array_equal(f,old[k][1]):continue
    data[sd+str(n)+k]=[v.ravel().tolist(),f.ravel().tolist()]
  print(sd,rows[-1],len(rows),flush=True)
 for path,head,values in [('checks122','側 結構甲 結構乙 檢查 V12間距mm 試版間距mm 試版共邊數',rows),('planes122','側 模型Y 結構 相對腋動脈向外mm 相對腋動脈向前mm',planes),('adjacent122','側 結構 對V12新增相交ID 對V12消失相交ID',other)]:
  with open(path+'.csv','w',encoding='utf-8-sig') as f:csv.writer(f).writerows([head.split(),*values])
 json.dump(data,open('parts122.json','w'),ensure_ascii=False)
if __name__=='__main__':main()
