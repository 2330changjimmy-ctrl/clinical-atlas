from model149 import *
D.update(loadmesh('trial149'))
records=[r for r in list(csv.reader(open('after149.csv',encoding='utf-8-sig')))[1:] if int(r[-1])]
records.sort(key=lambda r:['肋','胸','掌','顱','腓','足'].index(r[0][0]))
def clusters(b,i,m):
 v,f=m;ix=np.where(((v>L[b])&(v<H[b])).all(1))[0]
 mask=np.zeros(len(v),bool);mask[ix]=depth(b,v[ix])>0
 edges=np.vstack([f[:,[j,(j+1)%3]] for j in range(3)])
 e=edges[mask[edges].all(1)];a=coo_matrix((np.ones(len(e)),e.T),shape=(len(v),len(v)))
 _,l=connected_components(a,directed=False)
 return sorted([np.where(l==k)[0] for k in np.unique(l[mask])],key=len,reverse=True)
if __name__=='__main__':
 for r in records:
  b,i=int(r[1]),int(r[3]);v,f=orig(i);l=labels(v,f)
  if float(r[5])<0 and i not in [2327,2186]:continue
  print(b,i,*[(int(l[k[0]]),len(k),v[k].mean(0).round(1).tolist(),np.ptp(v[k],axis=0).round(1).tolist()) for k in clusters(b,i,(v,f))[:2]],flush=True)
 for j,m in enumerate(M):
  if re.search(r'lobe of .*lung|lung\.|pleura|palmar arch|Pericardium',m[0],re.I):print(j,m[0])
