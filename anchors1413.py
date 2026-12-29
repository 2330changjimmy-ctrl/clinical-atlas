from joint1413 import *
d=read_cache('joint13')
for row in pending:
 b,i=int(row[1]),int(row[3]);s=np.sign(float(row[5]));l=s>0
 if b>130 and b!=228:continue
 if b==228:
  team={1295 if l else 1296:.25}
  dirs=[[s*x,0,z]for x in [.36,.15,.08,.04,.02,0]for z in [-.2,-.08,-.04,-.02,0]]
  anchors=[np.array([[s*1.8,h,10.5-(h-132)*.32]]) for h in [135.6,137.1,138.6,140.1]]
 else:
  team={2232 if l else 2229:1} if b in [88,89] else {2395 if l else 2393:.7} if i in [2399,2400] else {2400 if l else 2399:.45}
  dirs=[[s*x,y,z]for z in [.12,.07,.04,.02]for x,y in [(0,0),(.04,0),(-.04,0),(0,-.04),(0,.04)]]
  p=contacts(src(i),b)
  anchors=[p,p[:1],p[-1:]]
 for p in anchors:
  for radius in ([1.2,2.4] if b==228 else [.5,.9]):
   joint(d,i,b,team,p,radius,dirs)
 print('evaluated',b,i)
cache('anchor13',d)
