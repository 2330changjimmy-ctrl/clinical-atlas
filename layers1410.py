from guard1410 import *
d=loadmesh('update1410')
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
with open('layers1410.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([['區域','側','物件','名稱','軸','切面','舊X','舊Y','舊Z','新X','新Y','新Z'],*rows])
with open('chest1410.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['血管','名稱','鄰近物件','名稱','舊內點','舊相交面取樣','新內點','新相交面取樣'])
 for i in [2166,2319,2169,2321]:
  for j in [228,1295,1296,2825,2826,2827,2828,2829,1952,2566]:
   w.writerow([i,M[i][0],j,M[j][0],*risk(src(i),j),*risk(d.get(i,src(i)),j)])
