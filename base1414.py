from bundles1413 import *
for k,delta in json.load(open('update1413.json'))['edits'].items():
 i=int(k);v,f=src(i);v=v.copy();a=np.array(delta).reshape(-1,4);v[a[:,0].astype(int)]=a[:,1:]
 initial[i]=(v,f);L[i]=v.min(0);H[i]=v.max(0)
ob.cache_clear()
prev=list(csv.reader(open('review1413.csv',encoding='utf-8-sig')))[1:]
pending=[r for r in prev if int(r[10])]
assert len(pending)==27
from local146 import ray
def write14(name,rows):
 with open(name+'1414.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows(rows)
if __name__=='__main__':
 for i,m in enumerate(M):
  if re.search(r'collateral branch|intercostal|palmar arch|branch.*vagus|vagal|recurrent laryngeal',m[0],re.I):print(i,m[0],len(m[2]))
 for i in [1375,1376,1455,1453,1500,1502,2129,228,1295,1296]:
  print(i,len(src(i)[0]),len(set(labels(*src(i)))),closed(i),[(j,M[j][0]) for j in touched(i,src(i)) if 1350<=j<=1555])
# Use indexed edges, not pixel proximity, to separate disconnected cross sections.
def contours(v,f,z):
 mask=v[:,2]>z;ff=f[mask[f].any(1)&~mask[f].all(1)]
 adj={}
 for a,b,c in ff:
  e=[tuple(sorted((j,k))) for j,k in [(a,b),(b,c),(c,a)] if mask[j]!=mask[k]]
  for j,k in [e,e[::-1]]:adj.setdefault(j,[]).append(k)
 while adj:
  stack=[next(iter(adj))];pts=[];loop=True
  while stack:
   p=stack.pop()
   if p not in adj:continue
   q=adj.pop(p);loop &= len(q)==2;stack.extend(q)
   a,b=v[list(p)];pts.append(a+(b-a)*(z-a[2])/(b[2]-a[2]))
  t=np.array(pts)
  if len(t)>2 and abs(t[:,0].mean())>7:yield t,loop
