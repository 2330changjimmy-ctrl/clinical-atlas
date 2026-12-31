from base1420 import *
def palmfit(i,s):
 v,f=src(i);base=touched(i,(v,f));old={j:count((v,f),j) for j in base}
 u=v.copy();x,y,z=v.T
 for cx in [25.94,26.35,27.1,27.85,28.7,29.4,30]:
  best=0;chosen=u
  for width in [.45,.8,1.35,2]:
   w=np.maximum(0,1-((s*x-cx)/width)**2-((y-86.15)/1.6)**2)**2
   for h in [.6,.38,.22,.1,.05]:
    for dx in [0,-.4,.4]:
     delta=w[:,None]*[s*h*dx,0,h]
     score=delta[:,2].sum()
     if score<=best:continue
     t=(u+delta).astype('f').astype(float)
     if not safe(v,t,f):continue
     o=obj(t,f)
     if any(meshcount(o,j)>old[j] for j in [1142,1154,1143,1155,1248,1249] if j in base):continue
     if any(hit(o,ob(j)) for j in set(near(t))-base-{i}):continue
     if any(meshcount(o,j)>old[j] for j in base):continue
     if any(not hit(o,ob(j)) for j in base if M[j][1]==M[i][1]):continue
     if any(risk((t,f),j)[0]>risk((v,f),j)[0]for j in base if j<280):continue
     best=score;chosen=t
  u=chosen
 print(i,profile(i,(v,f)),profile(i,(u,f)),np.max(np.linalg.norm(v-u,axis=1)))
 return u,f
cache('palm20',{2232:palmfit(2232,1),2229:palmfit(2229,-1)})
