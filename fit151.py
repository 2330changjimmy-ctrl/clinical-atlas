from integrate15 import *
mirror={a:b for a,b,t,s in data("registry")["relations"] if s=="名稱配對"}
for k,(v,f) in data("shared15")["meshes"].items():
 i=int(k);raw[i]=(*raw[i][:2],np.reshape(v,(-1,3)),np.reshape(f,(-1,3)))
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
ix=[1502,1499,1493,1494]
knots=[82.47,85.93,88.03,90.13,91.59]
def shifted(i,s,x,z):
 v,f=shear_split(*raw[i][2:],knots)
 v[:,0]+=s*x*np.interp(v[:,1],knots,[0,1,.52,.1,0])
 v[:,2]+=z*np.interp(v[:,1],knots,[0,1,1,.6,0])
 return v.astype('f').astype(float),f
if __name__=='__main__':
 ix=ix+[mirror[i]for i in ix]
 old=pairs(ix,False);log=[]
 for x in [1.05,1.3,1.65,2.]:
  for z in [-.9,-.45,0,.45]:
   for i in ix:mesh[i]=shifted(i,1 if i in ix[:4] else -1,x,z)
   b=pairs(ix,True)
   log.append([x,z,len(b.keys()-old.keys()),len(old.keys()-b.keys()),str(sorted(b.keys()-old.keys()))])
   print(log[-1],flush=True)
 with open('femoral151.csv','w',encoding='utf-8-sig',newline='')as fp:csv.writer(fp).writerows([['外移參數','前移參數','新增','解除','新增配對'],*log])
