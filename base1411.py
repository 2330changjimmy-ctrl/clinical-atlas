from guard1410 import *
initial.update(loadmesh('update1410'))
ob.cache_clear()
for i,(v,f) in initial.items():L[i]=v.min(0);H[i]=v.max(0)
todo=[r for r in list(csv.reader(open('review1410.csv',encoding='utf-8-sig')))[1:] if int(r[10])]
assert len(todo)==33
if __name__=='__main__':
 for r in todo:
  b,i=int(r[1]),int(r[3]);m=src(i);a=scan(b,i,m)
  assert hit(ob(i),ob(b)) and a[2]==int(r[9])
  print(b,i,a[2],a[4],a[5:])
 for i,m in enumerate(M):
  if 'flexor digitorum' in m[0].lower() and L[i,1]>65:print(i,m[0])
 for i in [2213,2400,2395,1455,1375,1502,1969,1970]:
  print(i, [(j,M[j][0][:11])for j in sorted(touched(i,src(i))) if j<1350 or j>=2800][:18])
