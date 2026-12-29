"""Check complete local cross-section loops at 3 nearby planes."""
from merge148 import *
def check(b,v,f,p,a,h):
 t=v[f];t=t[(t[:,:,a].min(1)<h)&(t[:,:,a].max(1)>h)]
 if not len(t):return 0
 x=t.reshape(-1,3);y=np.roll(t,1,axis=1).reshape(-1,3)
 mask=(x[:,a]<h)!=(y[:,a]<h)
 x,y=x[mask],y[mask]
 pts=x+(y-x)*((h-x[:,a])/(y[:,a]-x[:,a]))[:,None]
 if not len(pts):return 0
 _,ind=np.unique(pts.round(7),axis=0,return_inverse=True);ind=ind.ravel()
 e=ind.reshape(-1,2)
 graph=coo_matrix((np.ones(len(e)),e.T),shape=(ind.max()+1,)*2)
 _,labs=connected_components(graph,directed=False)
 j=np.linalg.norm(pts-p,axis=1).argmin()
 group=labs[ind]==labs[ind[j]]
 if len(set(ind[group]))<3 or np.any(np.bincount(ind)[ind[group]]!=2):return 0
 loop=pts[group]
 if np.linalg.norm(pts[j]-p)>.5:return 0
 return int(np.all(depth(b,np.vstack([loop,loop.reshape(-1,2,3).mean(1),loop.mean(0)]))>0))
if __name__=='__main__':
 d=refine();rows=[]
 for r in list(csv.reader(open('triage148.csv',encoding='utf-8-sig')))[1:]:
  if not r[1].startswith('優先'):continue
  b,i=int(r[2]),int(r[4]);v,f=d.get(i,M[i][2:]);p=np.array(r[19:22],float)
  scores=[]
  for a in range(3):
   scores.append(sum(check(b,v,f,p,a,p[a]+offset) for offset in [-.09997,.00003,.10003]))
  rows.append([max(scores),*scores,*r[2:6],*p])
 with open('slices148.csv','w',encoding='utf-8-sig',newline='') as out:
  csv.writer(out).writerows([['相鄰三層最多命中','X','Y','Z','骨ID','骨名','對象ID','名稱','X位置','Y位置','Z位置'],*sorted(rows,reverse=True)])
 print(Counter(r[0] for r in rows))
