from trial149 import *
def costal(i,s,drop):
 v,f=orig(i);l=labels(v,f)
 j=np.argmin(np.linalg.norm(v-[s*10.8,127.3,8.8],axis=1))
 # On one branch use the oblique coordinate s*x+z. Shear parallel to y.
 levels=[15.13,18.54,21.23]
 u=v.copy();u[:,1]=s*v[:,0]+v[:,2]+30
 u[:,2]=v[:,1]
 w,g=shear_split(u,f,np.array(levels)+30)
 t=np.column_stack((w[:,0],w[:,2],w[:,1]-30-s*w[:,0]))
 k=labels(t,g);ix=k==k[j]
 t[ix,1]-=np.interp(w[ix,1]-30,levels,[0,drop,drop])
 t[:len(v)][~ix[:len(v)]]=v[~ix[:len(v)]]
 return t.astype('f').astype(float),g
def candidate():
 d={}
 for s,ank,rc,th,vg,ul,leg in [(1,2289,[1481,1969,2326],[2166,2319,2167,2168,2320,2324],1376,[1455,1475],[1502,1499,1493,1494]),(-1,2287,[1480,1970,2327],[2169,2321,2171,2170,2323,2322],1375,[1453,1469],[1500,1498,1487,1488])]:
  d[ank]=ankle(ank,s,-.9,-1)
  for i in ([1538,1541,1542] if s==1 else [1531,1534,1535]):d[i]=move(i,[5.81,6.91,8.11,10.21,12.31,13.41],[0]*6,[0,-.9,-.7,-.74,-.32,0],s)
  for i,h in zip(rc,[1.04,.19,.16]):d[i]=costal(i,s,h)
  # Rejected sternum trial caused lung intersections. Keep baseline here.
  d[vg]=move(vg,[151.91,152.42,152.86,153.21],[0,.16,.16,0],[0,-.04,-.04,0],s)
  for i in ul:
   v,f=orig(i);t=v.copy();w=np.interp(v[:,1],[89.91,90.41,91.21,91.81],[0,1,1,0])*np.clip((26.31-abs(v[:,0]))/.39,0,1)
   t+=w[:,None]*[s*.06,0,.08];d[i]=t.astype('f').astype(float),f
  for i in leg:d[i]=move(i,[85.81,86.35,86.89,87.41],[0,.15,.15,0],[0,-.06,-.06,0],s)
 return d
def intersect(d):
 o={i:obj(*m) for i,m in d.items()};p={}
 for i,(v,f) in d.items():
  for j in np.where(((L<=v.max(0))&(H>=v.min(0))).all(1))[0].tolist()+list(d):
   if j in d and j<=i:continue
   if j not in d and j in D:o[j]=obj(*D[j])
   r=fcl.CollisionResult()
   if fcl.collide(o[i],o[j] if j in o else O(j),fcl.CollisionRequest(enable_contact=True),r):p[tuple(sorted((i,j)))]=r.contacts[0].pos.tolist()
 return p
def run():
 d=candidate()
 for i,(v,f) in d.items():
  assert labels(v,f).max()==labels(*orig(i)).max()
  if i in [1455,1475,1453,1469]:print('flip',i,np.sum((normal(v,f)*normal(*orig(i))).sum(1)<=0))
  if i in [1481,1480,2326,2327]:print('rib',i,scan(224 if i in [1481,2326] else 225,i,(v,f))[2:4])
 print('checking',flush=True)
 a=intersect({i:orig(i) for i in d});b=intersect(d)
 print(len(a),len(b),flush=True)
 for p in sorted(a.keys()^b.keys()):print('+' if p in b else '-',*p,M[p[0]][0][:13],M[p[1]][0][:13])
 with open('changes149.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['甲','名稱','乙','名稱','V14.8','V14.9']]+[[i,M[i][0],j,M[j][0],int((i,j) in a),int((i,j) in b)] for i,j in sorted(a.keys()|b.keys())])
 json.dump(dict(meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in d.items()},hits=[[i,j,*p] for (i,j),p in b.items()]),open('trial149.json','w'))
 audit(D|d,'after149.csv')
if __name__=='__main__':run()
