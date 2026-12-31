"""Run python ankle15.py before this script. Tests cover the shared candidate only."""
from integrate15 import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def pieces(v,f):
 return connected_components(coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),)*2),directed=False,return_labels=False)
def ray(m,x,y):
 v,f=m[2:];a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
 d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
 s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d
 t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
 return (a[:,2]+s*u[:,2]+t*w[:,2])[(s>=0)&(t>=0)&(s+t<=1)]
def inside(v,j):
 p=raw[j][2];q=v[((v>=p.min(0))&(v<=p.max(0))).all(1)]
 return sum(int((ray(raw[j],x,y)>z).sum()%2) for x,y,z in q)
for i,v in data('ankle15')['v'].items():
 i=int(i);mesh[i]=(np.reshape(v,(-1,3)),mesh[i][1])
targets={2245:[90],2410:[90],2242:[91],2406:[91],2289:[58,66],2287:[59,67],2471:[6],2469:[7],1517:[63],1521:[62]}
ids=list(targets)
for i in ids:
 v,f=mesh[i];assert np.isfinite(v).all() and f.max()<len(v) and f.min()>=0
 print(i,raw[i][0],pieces(*raw[i][2:]),pieces(v,f),[(j,inside(v,j)) for j in targets[i]],flush=True)
a,b=check(ids)
assert not b.keys()-a.keys()
assert all(tuple(sorted((i,j))) in a.keys()-b.keys() and not inside(mesh[i][0],j) for i in ids for j in targets[i])
assert all(pieces(*mesh[i])==pieces(*raw[i][2:]) for i in ids)
with open('compare15.csv','w',encoding='utf-8-sig') as fp:
 w=csv.writer(fp);w.writerow(['A','名稱','B','名稱','原相交面數（受網格密度影響）','共用相交面數','狀態'])
 for i,j in sorted(a.keys()|b.keys()):
  w.writerow([i,raw[i][0],j,raw[j][0],a.get((i,j),[0])[0],b.get((i,j),[0])[0],'仍相交' if (i,j) in b else '解除'])
with open('adoption15.csv','w',encoding='utf-8-sig') as fp:
 w=csv.writer(fp);w.writerow(['ID','名稱','歷次試調或分段','共用版採用','複核'])
 for i,o in enumerate(data('registry')['objects']):
  w.writerow([i,raw[i][0] if i<len(raw) else o.get('name',o.get('alias')),','.join(hist.get(i,[])),'15 踝部微調' if i in (2287,2289) else '累積幾何初篩' if i in ids else '原圖' if i<len(raw) else '驗收限定推估' if i in hist else '缺失待核','待專業複核'])
json.dump(dict(meshes={i:[x.ravel().tolist()for x in mesh[i]]for i in ids},hits=[[i,j,*p]for (i,j),(n,p)in b.items()],history=hist),open('shared15.json','w'),separators=(',',':'))
