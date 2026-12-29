from slices148 import *
from scipy.spatial.transform import Rotation
def verify(b,i,p,m):
 v,f=m
 R=Rotation.from_rotvec([.43,-.27,.53]).as_matrix()
 t=np.ascontiguousarray(tris(b)@R)
 q=np.ascontiguousarray([p@R]);out=np.zeros(1)
 ptr=lambda a:ctypes.c_void_p(a.ctypes.data)
 lib.depths(1,ptr(q),len(t),ptr(t),ptr(out))
 scores=[sum(check(b,v,f,p,a,p[a]+h+.00003) for h in [-.2,-.1,0,.1,.2]) for a in range(3)]
 return [int(out[0]>0),*scores]
def audit(d,file):
 rows=[]
 for r in list(csv.reader(open('slices148.csv',encoding='utf-8-sig')))[1:]:
  if r[0]!='3':continue
  b,i=int(r[4]),int(r[6]);p=np.array(r[8:],float)
  m=d.get(i,M[i][2:])
  group=next((s for k,s in [('rib','肋溝與肋下緣'),('sternum','胸骨旁深層'),('Talus','內踝後方'),('Tibia','內踝後方'),('Parietal','顱腔及骨板'),('Fibula','腓骨旁'),('metatarsal','足背及足底')] if k in r[5]),'掌弓與腕掌骨')
  rows.append([group,*r[4:],*verify(b,i,p,m),*scan(b,i,m)[2:4],int(hit(O(b),obj(*m)))])
 assert len(rows)==55
 with open(file,'w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['通道','骨ID','骨','組織ID','組織','X','Y','Z','斜向六射線原點在骨內','X五層','Y五層','Z五層','骨內頂點','最大連片','表面相交'],*rows])
 print(Counter(r[0] for r in rows),Counter(max(r[9:12]) for r in rows),sum(r[8] for r in rows),flush=True)
if __name__=='__main__':audit(refine(),'audit149.csv')
