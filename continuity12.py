"""Cumulative V12 educational model. Dependencies in V12.md."""
from functools import lru_cache
from refine11 import load,key
from rebuild import *
import trimesh as tr, manifold3d as mf, networkx as nx
def start(base):
 global M
 M=base.copy()
 for name in ('candidate8','candidate11'):
  for s,data in load(name)['meshes'].items():
   i=int(s)
   v,f=data if name=='candidate8' else (data,M[i][3])
   M[i]=(*M[i][:2],np.reshape(v,(-1,3)).astype('f').astype(float),np.reshape(f,(-1,3)))
def boundary(f):
 e=np.sort(np.stack([f.ravel(),np.roll(f,1,1).ravel()],1),1)
 u,c=np.unique(e,axis=0,return_counts=True)
 assert max(c)<=2
 return [list(t) for t in nx.connected_components(nx.Graph(u[c==1].tolist()))]
def solid(i):
 v,f=M[i][2:];m=tr.Trimesh(v,f,process=False);tr.repair.fix_normals(m,multibody=True)
 edges=m.edges[tr.grouping.group_rows(m.edges_sorted,require_count=1).ravel()]
 fs=m.faces.tolist();vs=v.tolist()
 for t in boundary(f):
  n=len(vs);vs.append(v[t].mean(0).tolist())
  for a,b in edges:
   if a in t:fs.append([b,a,n])
 m=tr.Trimesh(vs,fs,process=False)
 tr.repair.fix_normals(m,multibody=True)
 return mf.Manifold(mf.Mesh64(m.vertices.copy(),m.faces.copy().astype('uint64'),face_id=np.array([i]*len(f)+[999999]*(len(fs)-len(f)),dtype='uint64')))
def cut(m,h,above=True):
 s=1 if above else -1
 return m.trim_by_plane([0,s,0],h*s)
def section(m,h):
 v=cut(m,h).to_mesh64().vert_properties
 return v[np.abs(v[:,1]-h)<1e-7]
def hull(*rings):return mf.Manifold.hull_points(np.vstack(rings))
def union(*items):return mf.Manifold.batch_boolean(items,mf.OpType.Add)
def circle(center,r):
 t=np.arange(16)*np.pi/8
 return center+np.column_stack([r*np.cos(t),np.zeros(16),r*np.sin(t)])
def arm(ids,s):
 a,b,d=map(solid,ids)
 nex=144.49;div=147.9
 ring=circle([12.46*s,145.46,-2.71],.057)
 mid=circle([12.78*s,145.33,-2.37],.057)
 route=union(hull(ring,mid),hull(mid,section(b,nex)))
 lead=circle([10.72*s,147.14,-2.76],.085)
 bend=circle([10.44*s,147.46,-2.29],.091)
 trunk=union(hull(lead,bend),hull(bend,section(d,div)))
 return union(a,cut(b,nex,False),route,cut(d,div),trunk)
def branch(ids,neck):
 a,b,c=map(solid,ids)
 if neck:
  y,z=156.19,160.91
  p,q,r=section(a,y),section(b,z),section(c,z)
  center=(p.min(0)+p.max(0))/2
  s=np.sign(center[0]);h=center+[0,.18,0]
  e=circle(h+[0,0,.105],.282);i=circle(h+[0,0,-.105],.285)
  m=circle([3.52*s,157.14,.36],.245)
  n=circle([3.54*s,157.14,-.235],.235)
  return union(cut(a,y,False),cut(b,z),cut(c,z),hull(p,e,i),hull(e,m),hull(m,q),hull(i,n),hull(n,r))
 y,z=57.14,55.24
 p,q,r=section(a,y),section(b,z),section(c,z)
 h=(p.min(0)+p.max(0))/2+[0,-.14,-.047]
 e=circle(h+[0,0,.025],.172);i=circle(h+[0,0,-.204],.054)
 return union(cut(a,y),cut(b,z,False),cut(c,z,False),hull(p,e,i),hull(e,q),hull(i,r))
def straight(ids):
 a,b=map(solid,ids)
 v,w=[M[i][2] for i in ids]
 _,p,q=min((np.linalg.norm(v[p].mean(0)-w[q].mean(0)),p,q) for p in boundary(M[ids[0]][3]) for q in boundary(M[ids[1]][3]))
 x=v[p];y=w[q]
 return union(a,b,hull(x,y,x.mean(0)+.15*(x-x.mean(0))+[0,.045,-.045],y.mean(0)+.15*(y-y.mean(0))+[0,-.045,.045]))
cases=[
 ('後束與腋神經',[1413,1412,1399],[1411,1410,1557],[12.1,146,-2.35],6),
 ('坐骨神經分叉',[1537,1543,1538],[1530,1536,1531],[8.12,56.65,-4.26],4.8),
 ('頸動脈分叉',[1967,2074,2140],[1964,2073,2139],[3.4,158,.1],7.8),
 ('尺動脈與掌淺弓',[2231,2232],[2228,2229],[26.59,90.49,2.84],3),
 ('脛前動脈與足背動脈',[2266,2262],[2265,2259],[7.53,8.93,-1.57],3)]
def build(k,ids,s):
 if k==0:return arm(ids,s)
 if k in [1,2]:return branch([ids[0],ids[2],ids[1]] if k==1 else ids,k==2)
 return straight(ids)
def split_branches(v,f,tags,ids,k):
 # Split triangles at an interior plane, sharing all cut vertices.
 y=56.785 if k==1 else 157.025
 vs=v.tolist();fs=[];ts=[];edges={}
 for t,face in zip(tags,f.tolist()):
  if t or min(v[face,1])>=y or max(v[face,1])<=y:
   fs.append(face);ts.append(t);continue
  for sign in (1,-1):
   poly=[]
   for a,b in zip(face,face[1:]+face[:1]):
    if sign*(v[a,1]-y)>0:poly.append(a)
    if (v[a,1]<y)==(v[b,1]<y):continue
    edge=key(a,b)
    if edge not in edges:
     edges[edge]=len(vs)
     vs.append((v[a]+(y-v[a,1])/(v[b,1]-v[a,1])*(v[b]-v[a])).tolist())
    poly.append(edges[edge])
   for j in range(2,len(poly)):
    fs.append([poly[0],poly[j-1],poly[j]]);ts.append(0)
 v=np.asarray(vs,dtype='f').astype(float);f=np.asarray(fs);tags=np.asarray(ts,dtype=int)
 branch=(v[f,1].mean(1)-y)*(1 if k==2 else -1)>0
 sub=f[branch]
 cc=list(nx.connected_components(nx.Graph(np.stack([sub.ravel(),np.roll(sub,1,1).ravel()],1).tolist())))
 for c in cc:
  mask=branch&np.isin(f[:,0],list(c))
  group=set(tags[mask])-{0}
  assert len(group)==1,(y,group)
  tags[mask]=group.pop()
 tags[tags==0]=ids[0]
 return v,f,tags
def reconstruct(k,ids,s):
 m=build(k,ids,s)
 assert all(part.genus()==0 for part in m.decompose())
 mesh=m.to_mesh64();v=mesh.vert_properties.astype('f').astype(float)
 tags=np.asarray(mesh.face_id).copy();f=mesh.tri_verts.astype(int)
 keep=tags!=999999;tags=tags[keep];f=f[keep]
 # Share the same boundary coordinates in the individual selectable meshes.
 new=tags==0
 if k==0:tags[new]=np.where(v[f[new],1].mean(1)>146,ids[2],ids[1])
 elif k in (1,2):v,f,tags=split_branches(v,f,tags,ids,k)
 else:tags[new]=ids[0]
 assert set(tags)==set(ids)
 assert len(boundary(f))==[4,7,3,2,2][k]
 t=tr.Trimesh(v,f,process=False)
 assert t.is_winding_consistent and t.area_faces.min()>0
 segments=t.split(only_watertight=False,repair=False)
 assert len(segments)==(3 if k==1 else 1)
 parts={};edges={}
 for i in ids:
  ff=f[tags==i];ind,loc=np.unique(ff.ravel(),return_inverse=True)
  parts[i]=(v[ind],loc.reshape(-1,3))
  edges[i]={tuple(sorted(e)) for e in zip(ff.ravel(),np.roll(ff,1,1).ravel())}
  assert len(boundary(ff))==len(boundary(M[i][3]))+(int(i==ids[0])*(2 if k==0 else 1 if k in (1,2) else 0)),(i,len(boundary(ff)))
 seams=[]
 for i in ids[1:]:
  seam=nx.Graph(list(edges[i]&edges[ids[0]]))
  assert len(seam)>=3 and nx.is_connected(seam) and all(n==2 for _,n in seam.degree()),(i,len(seam),list(seam.degree()))
  seams.append([i,len(seam),v[list(seam)].mean(0).round(5).tolist(),v[nx.cycle_basis(seam)[0]].tolist()])
 return parts,seams
def save(name,rows):
 with open(name+'12.csv','w',encoding='utf-8-sig',newline='') as file:csv.writer(file).writerows(rows)
def run(base):
 start(base)
 out={};seams=[];review=[];joints=set()
 prior={key(r[4],r[5]):r for r in load('candidate11')['routes']}
 for k,(label,left,right,xyz,size) in enumerate(cases):
  for s,ids in [(1,left),(-1,right)]:
   parts,joins=reconstruct(k,ids,s);out.update(parts)
   review.append(dict(label=label,side=s,ids=ids,center=[s*xyz[0],*xyz[1:]],size=size,seams=joins))
   for i,count,point,ring in joins:
    j=ids[0];joints.add(key(i,j))
    gap=distance(obj(*M[i][2:]),obj(*M[j][2:]))*1710.5/180
    seams.append([label,'左' if s==1 else '右',j,i,M[j][0],M[i][0],round(gap,5),count,*point])
 save('seams',[['區域','側別','ID1','ID2','結構一','結構二','V11間距mm','V12共邊數','X','Y','Z']]+seams)
 print('joined',len(seams),flush=True)
 H={tuple(r[:2]):r[2:] for r in load('detailHits')}
 for name in ['candidate8','candidate11']:
  p=load(name);H={k:r for k,r in H.items() if all(str(i) not in p['meshes'] for i in k)}
  H.update({tuple(r[:2]):r[2:] for r in p['hits']})
 G={k:r for k,r in H.items() if not set(k).intersection(out)}
 L=np.array([out.get(i,(v,f))[0].min(0) for i,(_,_,v,f) in enumerate(M)])
 U=np.array([out.get(i,(v,f))[0].max(0) for i,(_,_,v,f) in enumerate(M)])
 @lru_cache(None)
 def get(i):return obj(*out.get(i,M[i][2:]))
 for i in out:
  for j in np.where(((L<=U[i])&(U>=L[i])).all(1))[0].tolist():
   if i==j or (j in out and j<i):continue
   a,b=key(i,j);r=fcl.CollisionResult()
   if fcl.collide(get(a),get(b),fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),r):
    G[a,b]=np.round(r.contacts[0].pos,5).tolist()
 assert joints<=G.keys()
 assert not (G.keys()-H.keys()-joints)
 changes=[['ID1','ID2','結構一','結構二','V11','V12','分類']]
 for a,b in sorted((G.keys()^H.keys())|joints):
  k=(a,b)
  changes.append([a,b,M[a][0],M[b][0],int(k in H),int(k in G),'接縫' if k in joints else '待查'])
 save('changes',changes)
 print('review',[(r[0],r[1],r[5]) for r in changes[1:] if r[-1]=='待查'])
 rows=[['區域','側別','ID1','ID2','V11間距mm','V12間距mm','V11相交','V12相交','V12共邊']]
 for pair,r in prior.items():
  a,b=pair;d=round(distance(get(a),get(b))*1710.5/180,5) if a in out or b in out else r[7]
  rows.append([r[1],r[3],a,b,r[7],d,r[9],int(pair in G),int(pair in joints)])
  if r[9]:assert pair in G,pair
 save('channels',rows)
 import tempfile,os,junctions
 root=Path.cwd()
 with tempfile.TemporaryDirectory() as tmp:
  try:
   os.chdir(tmp)
   json.dump({'meshes':{i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in out.items()}},open('candidate.json','w'))
   junctions.check(M)
   rows26=list(csv.reader(open('junctions7.csv',encoding='utf-8-sig')))
   rows26[0][-2:]=['V11端區接觸','V12端區接觸']
   assert all(row[-2:]==['1','1'] for row in rows26[1:])
  finally:os.chdir(root)
 save('junctions',rows26)
 json.dump(dict(meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in out.items()},hits=[[*k,*r] for k,r in G.items() if set(k).intersection(out)],review=review),open('candidate12.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':run(list(read('detail.bin')))
