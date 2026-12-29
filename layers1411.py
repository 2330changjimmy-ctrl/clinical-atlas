from base1411 import *
from local146 import ray
d=read_cache("final11")
rows=[]
for s in [1,-1]:
 for group,ids,axis,levels in [
  ('第六肋骨後外側',[2326,1969,1481] if s==1 else [2327,1970,1480],2,[-4,-3,-2]),
  ('頸動脈鞘',[1376,1967,2359] if s==1 else [1375,1964,2358],1,[152.43,152.65,152.85]),
  ('尺神經淺支',[1455,1475] if s==1 else [1453,1469],1,[90.5,90.8,91]),
  ('股三角',[1502,2307,2481] if s==1 else [1500,2305,2478],1,[86.35,86.6,86.89])]:
  for h in levels:
   for i in ids:
    row=[group,'左' if s==1 else '右',i,M[i][0],'XYZ'[axis],h]
    for v,f in [src(i),d.get(i,src(i))]:
     if axis==2:
      l=labels(v,f);f=f[l[f[:,0]]==3]
     ix=[2,1,0] if axis==2 else [1,0,2]
     q=section(v[:,ix],f,h)[:,ix]
     if axis==2:q=q[abs(q[:,0])>10]
     row.extend(q.mean(0).round(4) if len(q) else ['']*3)
    rows.append(row)
with open('layers1411.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([['區域','側','物件','名稱','軸','切面','舊X','舊Y','舊Z','新X','新Y','新Z'],*rows])
with open('chest1411.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['血管','名稱','鄰近物件','名稱','舊內點','舊相交面取樣','新內點','新相交面取樣'])
 for i in [2166,2319,2169,2321]:
  for j in [228,1295,1296,2825,2826,2827,2828,2829,1952,2566]:
   w.writerow([i,M[i][0],j,M[j][0],*risk(src(i),j),*risk(d.get(i,src(i)),j)])
with open('palm1411.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['側','弓ID','X','Y','弓表面Z','鄰近ID','組織','同線最背側Z','同線最掌側Z','相對於弓表面'])
 for i in [2213,2212,2400,2399]:
  s=1 if i in [2213,2400] else -1
  v,f=d.get(i,src(i))
  for x,y,z in v[np.unique(cKDTree(v).query([[s*a,b,c] for a,b,c in [(26.44,88.29,2.68),(26.09,87.41,2.61),(27.06,87.22,2.51),(28.27,86.84,2.26)]])[1])]:
   for j in [88,82,86,120,525,553,1142,1154,1158,1248,1325]:
    j+=int(s<0)
    q=ray([None,None,*src(j)],x,y)
    w.writerow(['左' if s==1 else '右',i,x,y,z,j,M[j][0],*([min(q),max(q),'掌側' if min(q)>z else '背側' if max(q)<z else '深度重疊'] if len(q) else ['','','同線無交點'])])
  # Additional sampling along the arch for each ligament.
  for j in [525+int(s<0),553+int(s<0)]:
   ix=np.where(((v[:,:2]>=L[j,:2])&(v[:,:2]<=H[j,:2])).all(1))[0]
   for x,y,z in v[ix[::max(1,len(ix)//150)]]:
    q=ray([None,None,*src(j)],x,y)
    if len(q):
     w.writerow(['左' if s==1 else '右',i,x,y,z,j,M[j][0],min(q),max(q),'掌側' if min(q)>z else '背側' if max(q)<z else '深度重疊'])
