from integrate15 import *
def fit(i,s,bones):
 # The earlier split is retained. Only X/Z vary as smooth functions of height.
 v,f=mesh[i];w=v.copy()
 y=v[:,1];ys=[5.41,6.91,8.01,9.91,11.91,13.41]
 dx=np.interp(y,ys,[0,1,1,.45,0,0])*s;dz=np.interp(y,ys,[0,1,1,.9,.35,0])
 w[:,0]+=.9*dx;w[:,2]+=dz
 assert np.allclose(w[:len(raw[i][2])],raw[i][2],atol=.0001)
 old=pairs([i],False);prev=pairs([i],True)
 soft=[j for j in range(len(raw)) if tuple(sorted([i,j])) in old and j not in bones]
 def costs(p):return sum(p.get(tuple(sorted([i,j])),[0])[0]for j in soft)
 best=costs(prev);chosen=v;log=[i,-.9,-1,best,best]
 for x in np.arange(-.4,-1.21,-.1):
  for z in np.arange(-.4,-1.31,-.1):
   u=w.copy();u[:,0]+=x*dx;u[:,2]+=z*dz;u=u.astype('f').astype(float)
   o=obj(u,f)
   if any(hit(o,orig(j)) for j in bones):continue
   mesh[i]=(u,f);q=pairs([i],True)
   if q.keys()-old.keys() or not prev.keys()<=q.keys() or costs(q)>=best:continue
   if any(q[k][0]>prev[k][0] for k in prev if any(1000<=j<1600 for j in k)):continue
   chosen=u;best=costs(q);log=[i,round(x,2),round(z,2),costs(prev),best]
 print(log,flush=True);mesh[i]=(chosen,f)
 return log
if __name__=='__main__':
 logs=[fit(2289,1,[58,66]),fit(2287,-1,[59,67])]
 json.dump(dict(rows=logs,v={i:mesh[i][0].ravel().tolist()for i in (2289,2287)}),open('ankle15.json','w'))
