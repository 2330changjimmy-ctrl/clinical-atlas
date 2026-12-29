from neuro147 import *
import ctypes,re
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
lib=ctypes.CDLL('./rays148.so')
def depth(b,q):
 t=tris(b);q=np.ascontiguousarray(q,dtype='d');d=np.zeros(len(q))
 ptr=lambda a:ctypes.c_void_p(a.ctypes.data)
 lib.depths(len(q),ptr(q),len(t),ptr(t),ptr(d))
 return d
@lru_cache(None)
def tris(b):return np.ascontiguousarray(M[b][2][M[b][3]],dtype='d')
@lru_cache(None)
def closed(b):
 edges=np.vstack([M[b][3][:,[j,(j+1)%3]] for j in range(3)])
 return bool((np.unique(np.sort(edges,axis=1),axis=0,return_counts=True)[1]==2).all())
def classify(b,i):
 bone=M[b][0].lower();name=M[i][0].lower()
 if re.search('cartilage|sinus of|molar|incisor|canine|premolar',bone):return '非一般骨體或牙齒'
 if re.search('nutrient|diploic|intraosseous|basivertebral|alveolar|dental|calcaneal branches',name):return '骨內供應或牙槽分支待辨'
 if re.search('vertebra|axis |atlas |sacrum|sphenoid|ethmoid|temporal|occipital|mandible|maxilla|palatine|lacrimal|nasal|frontal bone|hip bone|scapula',bone):return '含孔道或切跡待核'
 return '其他骨面待核'
def scan(b,i,m):
 v,f=m;ix=np.where(((v>L[b])&(v<H[b])).all(1))[0]
 d=np.zeros(len(v));d[ix]=depth(b,v[ix]);mask=d>0
 p=v[d.argmax()].round(4).tolist() if mask.any() else ['']*3
 edges=np.vstack([f[:,[j,(j+1)%3]] for j in range(3)])
 e=edges[mask[edges].all(1)];a=coo_matrix((np.ones(len(e)),e.T),shape=(len(v),len(v)))
 _,lab=connected_components(a,directed=False)
 biggest=int(np.bincount(lab[mask]).max()) if mask.any() else 0
 return [int(closed(b)),len(ix),int(mask.sum()),biggest,round(d.max(),5),*p]
if __name__=='__main__':
 old=models();source=list(csv.reader(open('bones147.csv',encoding='utf-8-sig')))[1:]
 assert len(source)==1241
 with open('scan148.csv','w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(['骨ID','骨名','對象ID','對象','類型','解剖分流','原面相交','邊皆雙面','盒內頂點','六向陽性','最大連片頂點','最深點軸向指標','X','Y','Z'])
  for r in source:
   b,i=int(r[0]),int(r[2]);w.writerow([*r[:5],classify(b,i),r[5],*scan(b,i,old.get(i,M[i][2:]))])
