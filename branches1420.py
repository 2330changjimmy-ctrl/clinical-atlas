from base1420 import *
def contours_at(i,axis,t,c=None):
 v,f=src(i)
 if c is not None:f=f[labels(v,f)[f[:,0]]==c]
 order=[0,2,1] if axis==1 else [0,1,2]
 return [(p.mean(0)[order],loop) for p,loop in contours(v[:,order],f,t)]
out=[]
for j in [0,1]:
 i=1481-j
 for c in range(9):
  for z in np.arange(-6.05,6.06,.125):
   q=contours_at(i,2,z,c)
   for p,loop in q:
    out.append([i,c,'Z',z,*p,len(q),int(loop)])
 for i in ((1463,1455,1461) if not j else (1459,1453,1457)):
  for y in np.arange(87.421,93.55,.025):
   q=contours_at(i,1,y)
   for p,loop in q:out.append([i,'','Y',y,*p,len(q),int(loop)])
for i in sorted(set(r[0] for r in out)):
 a=[r for r in out if r[0]==i];print(i,Counter(r[-2] for r in a),min(r[3] for r in a),max(r[3] for r in a),sum(r[-1] for r in a))
with open('branches1420.csv','w',encoding='utf-8-sig',newline='') as fp:
 csv.writer(fp).writerows([['ID','連通片','軸','切面','X','Y','Z','該片輪廓數','閉環'],*out])
