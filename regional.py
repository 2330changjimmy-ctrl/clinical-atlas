"""Representative anatomical landmarks in the original atlas and candidate."""
from rebuild import *
regions=[
('斜角肌間隙',[(1401,740),(1401,742),(1401,744),(1401,216),(1968,740),(1968,742),(2413,740),(1401,2164)]),
('顳顎與頭部',[(164,158),(790,164),(792,164),(796,164),(1353,1360)]),
('頸椎',[(740,255),(742,256),(2164,255),(2164,256),(1401,254)]),
('肋鎖間隙',[(1968,216),(1968,130),(2413,216),(2413,130),(2413,1293),(2240,1293),(1394,130),(1399,130)]),
('胸小肌下方',[(1289,2240),(1289,2412),(1289,1413),(2240,2412),(2240,2237)]),
('肩胛與肩關節',[(1408,132),(1412,90),(1226,90),(1228,90),(1230,90)]),
('上臂',[(1433,90),(1476,2237),(1463,90),(1134,132)]),
('手肘與前臂',[(1463,128),(1476,1148),(1476,1160),(1433,115)]),
('腕與手',[(1476,1325),(1463,102),(1463,88),(1476,117)]),
('胸廓',[(1481,222),(1481,224),(222,271),(224,270)]),
('腹部與橫膈',[(1272,2008),(1272,2751),(1974,2008),(1272,2771)]),
('腰椎與腰叢',[(1014,1502),(1014,1507),(1014,261),(1014,262)]),
('骨盆底',[(1574,68),(1574,264),(1507,68)]),
('髖與臀',[(1537,1006),(1537,60),(1537,68),(1006,264)]),
('大腿與膝',[(1537,1538),(1537,1543),(1538,2298),(2298,2476),(2298,2289)]),
('小腿',[(1543,62),(1543,1521),(1543,1529),(1538,1080),(1529,2266)]),
('踝與足',[(1538,58),(1538,1299),(1538,2289),(1538,1541),(1538,1542),(1070,1299)])]
def run(M):
 names=[m[0] for m in M]
 def mirror(i):
  n=names[i].replace('Left ','Right ')
  return names.index(n[:-2]+'.r' if n.endswith('.l') else n)
 patch=json.load(open('candidate.json'))['meshes'];cache={}
 def get(i,candidate):
  key=i,candidate and str(i) in patch
  if key not in cache:
   v,f=patch[str(i)] if key[1] else M[i][2:]
   cache[key]=obj(np.reshape(v,(-1,3)).astype('f').astype(float),np.reshape(f,(-1,3)))
  return cache[key]
 rows=[['區域','側別','ID1','ID2','結構一','結構二','原版距離 mm','試版距離 mm','原版相交','試版相交']]
 compact=[]
 for n,rels in regions:
  group=[]
  for x,y in rels:
   for s,(a,b) in enumerate([(x,y),(mirror(x),mirror(y))]):
    both=(x,y)==(mirror(x),mirror(y))
    if s and both:continue
    ds=[round(distance(get(a,k),get(b,k))*1710.5/180,3) for k in [False,True]]
    hs=[int(hit(get(a,k),get(b,k))) for k in [False,True]]
    rows.append([n,'共用' if both else '左右'[s],a,b,names[a],names[b],*ds,*hs]);group.append([0 if both else 1-2*s,a,b,*ds,*hs])
  compact.append(group)
 with open('regions7.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
 json.dump(compact,open('regional.json','w'))
 print(len(rows)-1)
if __name__=='__main__':run(list(read('detail.bin')))
