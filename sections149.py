from model149 import *
d=loadmesh('trial149')
rows=[]
for s in [1,-1]:
 for name,ids,axis,levels in [
  ('內踝',[2289,1538,2465] if s==1 else [2287,1531,2462],1,[7,8,9,9.6,10]),
  ('第六肋骨前外側',[2326,1969,1481] if s==1 else [2327,1970,1480],0,[s*k for k in [10.6,10.8,11]]),
  ('頸動脈鞘',[1376,1967,2359] if s==1 else [1375,1964,2358],1,[152.43,152.65,152.85]),
  ('手腕',[1455,1475] if s==1 else [1453,1469],1,[90.5,90.8,91]),
  ('股三角',[1502,2307,2481] if s==1 else [1500,2305,2478],1,[86.35,86.6,86.89])]:
  for level in levels:
   for i in ids:
    row=[name,'左' if s==1 else '右',i,M[i][0],'XY'[axis],level]
    for v,f in (orig(i),d.get(i,orig(i))):
     ix=[1,0,2] if axis else [0,1,2]
     p=section(v[:,ix],f,level)[:,ix]
     if not axis:
      lab=labels(v,f);branch=lab[np.argmin(np.linalg.norm(v-[s*10.8,127.3,8.8],axis=1))]
      p=section(v,f[lab[f[:,0]]==branch],level)
     if not axis:p=p[(p[:,2]>6)&(p[:,1]>124)&(p[:,1]<131)]
     row.extend(p.mean(0).round(4) if len(p) else ['']*3)
    rows.append(row)
with open('sections149.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['區域','側','ID','組織','軸','切面','舊X','舊Y','舊Z','新X','新Y','新Z'],*rows])
