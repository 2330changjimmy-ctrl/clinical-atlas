from joint1413 import *
d=read_cache('branches13')
for i,j,k,s in [(1455,1152,1475,1),(1453,1153,1469,-1)]:
 m=src(i);p=contacts(m,j)
 print(i,p.min(0),p.max(0))
 for r in [.55,.9,1.4]:
  dirs=[[s*x,y,z]for z in [.13,.08,.04,.02,0]for x,y in [(.1,0),(.06,0),(.03,0),(0,0),(.04,-.05)]]
  joint(d,i,j,{k:.65},p,r,dirs)
cache('neuro13',d)
with open('branches1413.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['神經','圖譜名稱','鄰近結構','名稱','原表面相交面','新表面相交面','備註'])
 for i,js in [(1375,[1964,2358,741,2162,2313]),(1376,[1967,2359,740,2164,1966]),(1455,[1152,1461,1475,1451,1454,1325]),(1453,[1153,1457,1469,1450,1452,1326]),(1500,[2305,2478,1487,1498,1033]),(1502,[2307,2481,1493,1499,1032])]:
  for j in js:
   w.writerow([i,M[i][0],j,M[j][0],count(src(i),j),count(d.get(i,src(i)),j),'接觸不等於神經連續或壓迫'])
