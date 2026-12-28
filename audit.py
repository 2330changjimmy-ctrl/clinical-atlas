# pip install numpy python-fcl
import numpy as np, fcl, struct,gzip,json,csv,sys
def read(file):
 d=gzip.open(file,'rb').read();o=0
 def arr(n):
  nonlocal o
  a=[]
  for i in range(n):
   x=s=0
   while True:
    b=d[o];o+=1;x|=(b&127)<<s
    if b<128:break
    s+=7
   a.append((x>>1)^-(x&1))
  return np.array(a)
 for name in json.load(open('structures.json')):
  k,c,n,m=struct.unpack_from('<4I',d,o);o+=16
  yield name,k,arr(n*3).reshape(-1,3).cumsum(0)/340+[0,90,0],arr(m).cumsum().reshape(-1,3)
 assert o==len(d)
 for name,(v,f) in json.load(open('fascia.json')).items():yield name,2,np.reshape(v,(-1,3))/1000,np.reshape(f,(-1,3))
def obj(v,f):
 b=fcl.BVHModel();b.beginModel(len(f),len(v));b.addSubModel(v,f);b.endModel();return fcl.CollisionObject(b)
def hit(a,b):return fcl.collide(a,b,fcl.CollisionRequest(),fcl.CollisionResult())>0
if __name__=='__main__':
 p=sys.argv[1];M=list(read(p+'.bin'));O=[obj(v,f) for _,_,v,f in M]
 L=np.array([v.min(0) for _,_,v,f in M]);H=np.array([v.max(0) for _,_,v,f in M])
 S='骨骼 關節韌帶 肌肉肌腱 神經 心血管 淋巴 內臟 體表'.split()
 A=np.zeros((8,8,2),int);N=np.zeros(len(M),int);pairs=[];points=[]
 for i,(name,k,v,f) in enumerate(M):
  for j in np.where(((L[:i]<=H[i])&(H[:i]>=L[i])).all(1))[0]:
   u,l,*_=M[j];a,b=sorted((k,l));res=fcl.CollisionResult();h=int(fcl.collide(O[i],O[j],fcl.CollisionRequest(num_max_contacts=1,enable_contact=p=='detail'),res)>0);A[a,b]+=[1,h]
   if h:N[i]+=1;N[j]+=1;pairs.append([i,int(j)]);points.append([i,int(j),*np.round(res.contacts[0].pos,4)] if p=='detail' else [i,int(j)])
 def save(s,rows):
  with open(p+s+'.csv','w',encoding='utf-8-sig') as r:csv.writer(r).writerows(rows)
 save('-groups',[['系統A','系統B','包圍盒重疊對數','網格相交對數']]+[[S[a],S[b],*A[a,b]] for a in range(8) for b in range(a,8)])
 save('-inventory',[['ID','組織','系統','頂點','面','相交對數','xmin','ymin','zmin','xmax','ymax','zmax']]+[[i,n,S[k],len(v),len(f),N[i],*np.round(L[i],4),*np.round(H[i],4)] for i,(n,k,v,f) in enumerate(M)])
 save('-pairs',[['ID1','組織1','ID2','組織2']]+[[i,M[i][0],j,M[j][0]] for i,j in pairs])
 print(p,len(M),A.sum((0,1)));json.dump(points,open(p+'Hits.json','w'))
