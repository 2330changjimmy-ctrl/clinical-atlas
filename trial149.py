from audit149 import *
D=refine()
def orig(i):return D.get(i,M[i][2:])
def move(i,ys,dx,dz,side=1):
 v,f=shear_split(*orig(i),ys)
 t=v.copy();t[:,0]+=side*np.interp(v[:,1],ys,dx);t[:,2]+=np.interp(v[:,1],ys,dz)
 return t.astype('f').astype(float),f
def ankle(i,s,x,z):
 return move(i,[5.41,6.91,8.01,9.91,11.91,13.41],[0,x,x,x*.45,0,0],[0,z,z,z*.9,z*.35,0],s)
def chest(i,s,x,z):
 return move(i,[126.01,131.01,133.51,137.51,140.81,143.51],[0,x,x,x,x*.6,0],[0,z,z,z*.8,z*.5,0],s)
def local(i,m):
 v,f=m;a,b=orig(i)
 # compare complete objects against nearby bounding boxes
 return contacts(i,v,f)
if __name__=='__main__':
 for i,fn,xs,zs in [(2289,ankle,[-.5,-.9,-1.2],[-.7,-1,-1.3]),(2166,chest,[0,.6,1.2],[-.9,-1.2]),(2319,chest,[0,.6,1.2],[-.9,-1.2])]:
  old=local(i,orig(i))
  for x in xs:
   for z in zs:
    m=fn(i,1,x,z);new=local(i,m)
    print(i,x,z,'bones',sorted(j for j in new if j<280),'+',new-old,'-',old-new,flush=True)
 for i,j in [(1502,2307),(1502,2481),(1455,1152),(1376,272)]:
  p=points(*orig(i),j);print(i,j,p.min(0),p.max(0))
def rib(i,dy,dz):
 v,f=orig(i);t=v.copy()
 w=np.clip(2-np.linalg.norm((np.abs(v)-[10.8,127.4,8.8])/[1.5,1.1,1.55],axis=1),0,1)
 t+=w[:,None]*[0,dy,dz]
 return t.astype('f').astype(float),f
def stern(i,s,x,z):
 return move(i,[128.31,131.23,133.51,137.51,140.81,142.71],[0,x,x,x,x*.6,0],[0,z,z,z*.74,z*.38,0],s)
def nerve(i,s,x,z):
 a,b=(152,154.1) if i<1400 else (90,91.2) if i<1480 else (84,86.5)
 return move(i,[a-.81,a+.03,b+.03,b+.74],[0,x,x,0],[0,z,z,0],s)
