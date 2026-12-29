from joint1413 import *
d={}
# Arterial contact graph, names and local bone intersections.
with open('cranial1413.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['起點','名稱','接觸物件','圖譜名稱','相交取樣','X','Y','Z','解讀'])
 for i in [2121,2128,2129,2125,2132,2110,2138]:
  for j in sorted(touched(i,src(i))):
   if j>=2400:continue
   p=contacts(src(i),j)
   w.writerow([i,M[i][0],j,M[j][0],len(p),*p.mean(0).round(4),'動脈接觸，方向待核' if 1950<j<2300 else '周圍結構'])
for s,vg,ul,leg in [(1,1376,1455,1502),(-1,1375,1453,1500)]:
 for i in [vg,ul,leg]:
  m=src(i);v,f=m;y=v[:,1]
  if i==leg:
   a,b=(2307,2481) if s==1 else (2305,2478)
   for j in [a,b]:
    pts=contacts(m,j)
    for h in [86,84,79,76,73]:
     p=pts[abs(pts[:,1]-h)<1.45]
     if not len(p):continue
     v,f=m;best=(count(m,a),count(m,b))
     for rad in [1.3,2.1]:
      w=local(v,f,p,rad)
      for t,dr in menu(i,(v,f),w,[[s*x,0,z] for x in [.12,.06,0] for z in [.24,.1,.05,.025]],protect=[994,995,1032,1033]):
       k=count(t,a),count(t,b)
       if sum(k)<sum(best) and k[0]<=best[0] and k[1]<=best[1] and safe(src(i)[0],t[0],f):
        d[i]=m=t;best=k;print(i,h,k)
  else:
   # At the wrist keep the distal communicating branch fixed.
   for width in [.7,1.2,.4]:
    raw=blend((abs(y-152.65)-.27)/width) if i==vg else blend((abs(y-90.95)-.1)/width)*blend((abs(v[:,0])-25.73)/.27)*blend((90.6-y)/.29)
    w=smooth(v,f,raw,.04)
    dirs=[[s*x,0,z] for x in [.12,.08,.04,.02] for z in [-.04,0,.02]] if i==vg else [[0,0,h]for h in [.08,.05,.025]]
    for t,dr in menu(i,m,w,dirs,protect=range(700,2600)):
     print(i,dr);d[i]=t;break
    if i in d:break
cache('branches13',d)
