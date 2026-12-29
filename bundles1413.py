from base1413 import *
pairs=[(2326,1969,1481),(2327,1970,1480)]
def sample(m,c):
 v,f=m;f=f[labels(v,f)[f[:,0]]==c];r=[]
 for z in np.linspace(-4,-2,21):
  q=section(v[:,[2,1,0]],f,z);y=q[abs(q[:,2])>8,1]
  if not len(y):return None
  r.append([np.mean(y),min(y),max(y)])
 return np.array(r)
def score(a,b,c):
 gap=np.minimum(a[:,0]-b[:,0],b[:,0]-c[:,0])
 clear=np.minimum(a[:,1]-b[:,2],b[:,1]-c[:,2])
 return (int(sum(gap>0)),int(sum(clear>0)),round(float(np.minimum(gap,.28).sum()),3))
def fits(i,c,role,s):
 m=src(i);v,f=m;l=labels(v,f);a=sample(m,c)
 yield m,a,0
 if c==3:return
 dirs=[[0,h,0]for h in ([.35,.23,.13,.07] if role==0 else [-.32,-.22,-.12,-.06] if role==1 else [-.82,-.68,-.54,-.4,-.27,-.16])]
 for width in [3.4,1.9,5]:
  w=smooth(v,f,blend((abs(v[:,2]+3)-1.2)/width)*(l==c))
  for t,dr in menu(i,m,w,dirs):
   yield t,sample(t,c),abs(dr[1])
   dirs=[r for r in dirs if r!=dr]
  if not dirs:break
def report(d):
 with open('bundles1413.csv','w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(['側','候選肋位','片段','版','Z','靜脈Y','動脈Y','神經Y','中心符合','上下分離'])
  for side,ids in zip(['左','右'],pairs):
   for c in range(9):
    for ver,m in [('14.12',{}),('14.13',d)]:
     a,b,g=[sample(m.get(i,src(i)),c)for i in ids]
     if any(q is None for q in (a,b,g)):continue
     for z,x,y,u in zip(np.linspace(-4,-2,21),a,b,g):
      w.writerow([side,c+3,c,ver,z,x[0],y[0],u[0],int(x[0]>y[0]>u[0]),int(x[1]>y[2] and y[1]>u[2])])
if __name__=='__main__':
 d={}
 for ids in pairs:
  for c in range(9):
   choices=[list(fits(i,c,r,1))for r,i in enumerate(ids)]
   if any(q[0][1] is None for q in choices):continue
   base=score(*(q[0][1] for q in choices));best=base+(0,);opt=None
   for combo in itertools.product(*choices):
    k=score(*(q[1] for q in combo))+(-sum(q[2] for q in combo),)
    if k>best and k[0]>=base[0] and k[1]>=base[1]:opt=combo;best=k
   print(ids[0],c,base,best)
   if opt and best[:2]>base[:2]:
    for i,(m,a,h) in zip(ids,opt):
     if not h:continue
     v,f=d.get(i,src(i));t=v.copy();ix=labels(v,f)==c;t[ix]=m[0][ix];d[i]=t,f
 cache('bundle13',d)
 report(d)
