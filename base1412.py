from fit1411 import *
for k,delta in json.load(open('update1411.json'))['edits'].items():
 i=int(k);v,f=src(i);v=v.copy();a=np.array(delta).reshape(-1,4);v[a[:,0].astype(int)]=a[:,1:]
 initial[i]=(v,f);L[i]=v.min(0);H[i]=v.max(0)
ob.cache_clear()
prev=list(csv.reader(open('review1411.csv',encoding='utf-8-sig')))[1:]
def contacts(m,j):
 r=fcl.CollisionResult()
 fcl.collide(obj(*m),ob(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r)
 return np.array([c.pos for c in r.contacts]).reshape(-1,3)
if __name__=='__main__':
 for i,js in [(1375,[1964,2358,741]),(1455,[1325,1461,1475]),(1502,[2307,2481,1493,1499]),(1500,[2305,2478]),(2166,[228,1295,2826]),(2213,[88,1142,525,553])]:
  for j in js:
   p=contacts(src(i),j)
   if len(p):print(i,j,len(p),p.min(0).round(2),p.max(0).round(2))
 for r in prev:
  if int(r[10]):
   b,i=int(r[1]),int(r[3]);v,f=src(i);p=contacts(src(i),b)
   print(b,i,len(v),p.min(0).round(1),p.max(0).round(1))
