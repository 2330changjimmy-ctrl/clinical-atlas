from local146 import *
def shear_split(v,f,levels):
 # Clip at each change in slope so adjacent faces share new edge vertices.
 v=list(v)
 for x in levels:
  cache={};faces=[]
  def point(i,j):
   key=tuple(sorted([i,j]))
   if key not in cache:
    a,b=v[i],v[j];cache[key]=len(v);v.append(a+(b-a)*((x-abs(a[1]))/(abs(b[1])-abs(a[1]))))
   return cache[key]
  for face in f:
   left=[];right=[]
   for i,j in zip(face,[*face[1:],face[0]]):
    (left if abs(v[i][1])<x else right).append(i)
    if (abs(v[i][1])<x)!=(abs(v[j][1])<x):
     k=point(i,j);left.append(k);right.append(k)
   for p in [left,right]:
    for k in range(2,len(p)):faces.append([p[0],p[k-1],p[k]])
  f=np.array(faces)
 return np.array(v),f
def shear(i,y,dx,dz):
 v,f=shear_split(*M[i][2:],y)
 t=v.copy();t[:,0]+=np.interp(v[:,1],y,dx);t[:,2]+=np.interp(v[:,1],y,dz)
 return t.astype('f').astype(float),f
def roots():
 rows=[]
 for i,sc,trunks in [(1401,740,[1387,1393,1397]),(1400,741,[1385,1390,1396])]:
  v,f=M[i][2:];g=labels(v,f)
  for h in range(7):
   p=f[g[f[:,0]]==h];o=obj(v,p)
   spine=sorted([252,253,254,255,256,257,265,269],key=lambda j:distance(o,O(j)))[:2]
   meet=[s for j,s in zip(trunks,['上幹','中幹','下幹']) if hit(o,O(j))]
   stats=Counter()
   for x in np.arange(1.4,6,.025)*(1 if i==1401 else -1):
    q=section(v,p,x)
    if not len(q):continue
    y=(q[:,1].max()+q[:,1].min())/2
    a,b=[ray(M[j],x,y) for j in (sc,sc+2)]
    stats['缺界' if not len(a) or not len(b) else '夾間' if b.max()<q[:,2].min() and q[:,2].max()<a.min() else '待查']+=1
   rows.append(['左' if i==1401 else '右',h+1,','.join(M[j][0] for j in spine),','.join(meet) or '未接觸',int(hit(o,O(sc))),int(hit(o,O(sc+2))),stats['夾間'],stats['待查'],stats['缺界']])
 with open('roots147.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['側','片段','最近兩椎骨','接觸神經幹','前斜角肌相交','中斜角肌相交','兩肌之間','待查','缺界'],*rows])
def models():
 edits={}
 for s,vg,hand,leg in [(1,1376,[1455,1475],[1502,1499,1493,1494]),(-1,1375,[1453,1469],[1500,1498,1487,1488])]:
  edits[vg]=shear(vg,[149.01,151.01,152.51,153.51,154.15,155.11,156.41],np.array([0,0,0,.42,1,1,0])*(-.5 if s==1 else .2),np.array([0,.22,.63 if s==1 else .24,1,1,.37,0])*(-.7 if s==1 else -.4))
  for i in hand:edits[i]=shear(i,[89.61,90.41,91.61,92.39],[0,-.15*s,-.15*s,0],[0]*4)
  for i in leg:edits[i]=shear(i,[84.01,86.71,88.61,91.31],[0,1.4*s,1.4*s,0],[0]*4)
 return edits
def audit(edits):
 rows=[];hits=[]
 for i,(v,f) in edits.items():
  old=contacts(i,*M[i][2:]);new=contacts(i,v,f)-set(edits)
  o=obj(v,f)
  for j,(a,b) in edits.items():
   if i!=j and hit(o,obj(a,b)):new.add(j)
  print(i,'+',new-old,'-',old-new,'neural',sorted(j for j in new if M[j][1]==3),flush=True)
  for j in sorted(new):
   if j in edits and i>j:continue
   r=fcl.CollisionResult();fcl.collide(o,obj(*edits[j]) if j in edits else O(j),fcl.CollisionRequest(enable_contact=True),r)
   hits.append([i,j,*r.contacts[0].pos.tolist()])
  assert labels(v,f).max()==labels(*M[i][2:]).max()
  for j in sorted(old|new):rows.append([i,M[i][0],j,M[j][0],int(j in old),int(j in new)])
 with open('contacts147.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['物件','名稱','對象','名稱','V12','V14.7'],*rows])
 json.dump(dict(meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in edits.items()},hits=hits),open('neuro147.json','w'))
if __name__=='__main__':
 roots();audit(models())
