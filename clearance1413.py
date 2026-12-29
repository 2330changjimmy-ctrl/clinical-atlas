"""Screen adjacent parasternal rays using the local artery's AP extent. No organ edits."""
from base1413 import *
from local146 import ray
with open('clearance1413.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['側','Y','向外偏移','動脈前後徑取樣','胸骨後緣','胸橫肌前緣','上肺葉前緣','可見間隙','判讀'])
 for s,i,m,k in [(1,2166,1295,2826),(-1,2169,1296,2829)]:
  v,f=src(i)
  for y in np.arange(132,142.1,.25):
   section0=section(v[:,[1,0,2]],f,y)
   x=section0[:,1].mean();span=np.ptp(section0[:,2])
   for dx in [0,.15,.3,.45,.6]:
    bone,mus,lung=[ray(M[j],x+s*dx,y) for j in [228,m,k]]
    upper=min(bone) if len(bone) else ''
    lower=max(mus) if len(mus) else ''
    lungZ=max(lung) if len(lung) else ''
    gap='';note='邊界不足'
    if len(bone) and len(mus):
     gap=upper-max(lower,lungZ if len(lung) else -np.inf)
     note='間隙不足' if gap<span else '僅前後徑可容納'
    w.writerow(['左' if s>0 else '右',y,dx,span,upper,lower,lungZ,gap,note])
