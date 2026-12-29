from scan148 import *
def loadmesh(file):
 return {int(i):(np.array(v).reshape(-1,3),np.array(f).reshape(-1,3)) for i,(v,f) in json.load(open(file+'.json'))['meshes'].items()}
base=loadmesh('local146')|loadmesh('neuro147')
def refine():
 d=base.copy()
 for s,vg,hand,leg in [(1,1376,[1455,1475],1493),(-1,1375,[1453,1469],1487)]:
  x,tail,z=(-.4,-.2,.84) if s==1 else (-.1,-.2,.5)
  d[vg]=shear(vg,[149.01,151.01,152.51,153.51,154.15,155.11,156.41],np.array([0,0,0,.65*x,x,tail,0])*s,[0,-.14 if s==1 else -.05,-.48 if s==1 else -.1,-z,-z,-.26 if s==1 else -.15,0])
  for i in hand:
   v,f=base[i];t=v.copy()
   t[:,2]+=.15*np.interp(v[:,1],[89.61,90.41,91.61,92.39],[0,1,1,0])*np.clip((26.65-abs(v[:,0]))/.5,0,1)
   d[i]=t.astype('f').astype(float),f
  v,f=shear_split(*base[leg],[12.01,14.51,30.31,33.01,40.01,42.01,44.71,46.51])
  t=v.copy()
  for ys,x,z in [([12.01,14.51,30.31,33.01],-.2,.1),([40.01,42.01,44.71,46.51],-.8,-.3)]:
   t+=np.interp(v[:,1],ys,[0,1,1,0])[:,None]*[x*s,0,z]
  d[leg]=t.astype('f').astype(float),f
 return d
def pairs(d):
 obs={i:obj(*m) for i,m in d.items()};p={}
 for i,(v,f) in d.items():
  for j in contacts(i,v,f)-set(d):
   p[tuple(sorted((i,j)))]=points(v,f,j)[0].tolist()
  for j in obs:
   if i>=j:continue
   r=fcl.CollisionResult()
   if fcl.collide(obs[i],obs[j],fcl.CollisionRequest(enable_contact=True),r):p[i,j]=r.contacts[0].pos.tolist()
 return p
if __name__=='__main__':
 d=refine()
 for i,(v,f) in d.items():
  assert labels(v,f).max()==labels(*base[i]).max()
  if i in (1455,1453,1475,1469):
   print(i,'normal',np.sum((normal(v,f)*normal(*base[i])).sum(1)<=0))
  assert np.isfinite(v).all()
 old=pairs({i:M[i][2:] for i in d});prior=pairs(base);cur=pairs(d)
 print('added',cur.keys()-prior.keys(),'removed',prior.keys()-cur.keys(),'vs V12',cur.keys()-old.keys(),len(old),len(prior),len(cur),flush=True)
 print('lost nerve pairs',[p for p in old.keys()-cur.keys() if all(M[k][1]==3 for k in p)])
 with open('compare148.csv','w',encoding='utf-8-sig',newline='') as out:
  csv.writer(out).writerows([['甲','名稱','乙','名稱','V12','合併未微調','V14.8']]+[[i,M[i][0],j,M[j][0],*map(int,((i,j) in a for a in (old,prior,cur)))] for i,j in sorted(set(old)|set(prior)|set(cur))])
 json.dump(dict(meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in d.items() if i in [1376,1375,1455,1475,1453,1469,1493,1487]},hits=[[i,j,*p] for (i,j),p in cur.items()]),open('merged148.json','w'))
