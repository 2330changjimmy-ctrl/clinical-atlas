"""Test triangles at adjacent X ends, excluding intersections farther along a structure."""
from rebuild import *
def check(M):
 patch=json.load(open('candidate.json'))['meshes']
 rows=[['側別','接續','近端物件','遠端物件','原版端區接觸','試版端區接觸']]
 def end(i,trial,outer,k=None):
  v,f=[np.reshape(t,(-1,3)) for t in patch[str(i)]] if trial and str(i) in patch else M[i][2:]
  v=v.astype('f').astype(float)
  if k is not None:f=f[labels(v,f)[f[:,0]]==k]
  x=np.abs(v[f,0]);s=(x-x.min())/(x.max()-x.min())
  from trimesh.intersections import slice_faces_plane
  a=np.sign(v[f[0,0],0]);cut=x.min()+(.75 if outer else .25)*(x.max()-x.min())
  p,t,*_=slice_faces_plane(v,f,np.array([a if outer else -a,0,0]),np.array([a*cut,0,0]))
  assert len(t)>0
  return obj(p,t)
 for side,root,trunks,divs,art,ax,vein,av in [('左',1401,[1387,1393,1397],[1389,1388,1394,1395,1398,1399],1968,2240,2413,2412),('右',1400,[1385,1390,1396],[1555,1386,1391,1392,1556,1557],1965,2243,2414,2408)]:
  def row(key,i,j,k=None):
   rows.append([side,key,M[i][0],M[j][0],*[int(hit(end(i,b,True,k),end(j,b,False))) for b in (False,True)]])
  for k,a in enumerate([0,0,1,2,2]):row('根片段 '+str(k+1),root,trunks[a],k)
  for k,d in enumerate(divs):row('幹分支',trunks[k//2],d)
  row('動脈',art,ax);row('靜脈',vein,av)
 with open('junctions7.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
 print(np.array([r[-2:] for r in rows[1:]]).sum(0))
if __name__=='__main__':check(list(read('detail.bin')))
