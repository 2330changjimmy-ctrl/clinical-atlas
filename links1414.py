from base1414 import *
from fit1414 import arches
d=read_cache('fit14')
rows=[['版本','弓ID','圖譜名稱','X','截面編號','輪廓中心Y','輪廓中心Z','封閉','同線屈肌群最深Z','同線屈肌群最淺Z','中心相對於屈肌群']]
for i in arches:
 s=1 if i in [2213,2232,2400,2395] else -1
 print('arch',i,L[i],H[i])
 for ver,m in [('14.13',src(i)),('14.14',d.get(i,src(i)))]:
  v,f=m
  for x in np.arange(24.025,33,.1)*s:
   for k,(p,loop) in enumerate(contours(v[:,[1,2,0]],f,x)):
    y,z,_=p.mean(0)
    q=np.concatenate([ray(M[j+int(s<0)],x,y) for j in (1142,1154,1158)])
    rows.append([ver,i,M[i][0],x,k,y,z,int(loop),*([q.min(),q.max(),'深' if z<q.min() else '淺' if z>q.max() else '投影重疊'] if len(q) else ['','','無同線參考'])])
write14('arches',rows)
# Query actual triangle pairs to map coincident pieces without welding them.
rows=[['結構','名稱','網格連通片','片間相交後群數','最大群所含片數','未與別片相交的片數']]
edges=[['結構','片段','相交物件','物件片段','X','Y','Z']]
for i in [1375,1376,1459,1463,1453,1455,1457,1461,1469,1475,1500,1502,1487,1493,1498,1499,2121,2128,2129,*arches]:
 v,f=d.get(i,src(i));l=labels(v,f);ids=np.unique(l[f]);pieces=[obj(v,f[l[f[:,0]]==c]) for c in ids]
 net=np.eye(len(ids))
 for a,b in itertools.combinations(range(len(ids)),2):
  if hit(pieces[a],pieces[b]):net[a,b]=net[b,a]=1
 n,lab=connected_components(coo_matrix(net),directed=False);counts=np.bincount(lab)
 rows.append([i,M[i][0],len(ids),n,max(counts),sum(counts==1)])
 for j in near(v):
  if i==j or not ((i<1600 and 1370<=j<=1555) or (i>=1600 and (j<280 or j==798 or 1950<j<2550))):continue
  u,g=d.get(j,src(j));res=fcl.CollisionResult()
  if not fcl.collide(obj(v,f),obj(u,g),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),res):continue
  h=labels(u,g);seen=set()
  for t in res.contacts:
   key=(l[f[t.b1,0]],h[g[t.b2,0]])
   if key not in seen:edges.append([i,key[0],j,key[1],*t.pos]);seen.add(key)
write14('pieces',rows);write14('links',edges)
