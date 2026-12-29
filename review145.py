"""V14.5 repeatable local checks on the displayed meshes. No mesh edits."""
from audit import *
from rebuild import labels
from collections import Counter
from functools import lru_cache
def load(name):return json.load(open(name+'.json'))
reg=load('registry')
mirror={a:b for a,b,t,s in reg['relations'] if s=='名稱配對'}
M=[(v.astype('f').astype(float),f) for _,_,v,f in read('detail.bin')]
sections=list(csv.DictReader(open('sections143.csv',encoding='utf-8-sig')))
data={};rows=[]
def mid(q):return (q.max(0)+q.min(0))/2
def plane(v,f,a,p):
 tri=v[f];u=tri.reshape(-1,3);d=np.roll(tri,-1,axis=1).reshape(-1,3)-u
 t=np.divide(p-u[:,a],d[:,a],out=np.full(len(u),-1.),where=d[:,a]!=0)
 return (u+t[:,None]*d)[(t>=0)&(t<=1)]
for version in (0,4):
 if version:
  for k in (8,11,12):
   for j,m in load('candidate'+str(k))['meshes'].items():
    i=int(j);v,f=m if k!=11 else (m,M[i][1])
    M[i]=np.reshape(v,(-1,3)).astype('f').astype(float),np.reshape(f,(-1,3))
 for sign,side in [(1,'左'),(-1,'右')]:
  def ID(i):return i if sign==1 else mirror[i]
  @lru_cache(None)
  def mesh(i):
   v,f=M[ID(i)];return v*[sign,1,1],f
  def cut(i,a,p):return plane(*mesh(i),a,p)
  def add(r,t,label,ids,a,p,result,part=0):
   ids=[ID(i) for i in ids];p=round(float(p)*(sign if a==0 else 1),3)
   key=f'{r}-{t}-{version}-{sign}'
   data.setdefault(key,[]).append([label,ids,a,p,result,part])
   rows.append([r,t,version,side,label,' '.join(map(str,ids)),'XYZ'[a],p,result])
  for n,name in enumerate([f'片段{i}' for i in range(1,6)]+['鎖骨下動脈','鎖骨下靜脈']):
   qq=[list(q.values()) for q in sections if list(q.values())[:3]==[str(version),side,name]]
   valid=[q for q in qq if q[-1]!='邊界不足'];bad=[q for q in valid if q[-1]=='待查']
   pool=bad or valid or qq
   add(6,0,name+(' · 兩肌間' if n<6 else ' · 前斜角肌前方'),[740,742,1401 if n<5 else (1968 if n==5 else 2413)],0,abs(float(pool[len(pool)//2][3])),f'符合 {len(valid)-len(bad)} ｜ 待查 {len(bad)} ｜ 缺邊界 {len(qq)-len(valid)}',n+1 if n<5 else 0)
  for x in (5,6,7):
   c,r,a,v=[cut(i,0,x)[:,1:] for i in [130,216,1968,2413]]
   # Separate anterior rib arc at the largest gap in anteroposterior coordinates.
   z=np.sort(r[:,1]);k=np.argmax(np.diff(z));front=r[r[:,1]>=z[k+1]]
   assert z[k+1]-z[k]>.2
   order=[mid(c)[0]>mid(front)[0],mid(c)[1]>mid(v)[1]>mid(a)[1],min(mid(v)[0],mid(a)[0])>mid(front)[0]]
   add(6,1,'肋鎖間隙 · '+{5:'內段',6:'中段',7:'外段'}[x],[130,216,1968,2413],0,x,' ｜ '.join(l+(' ✓' if ok else ' 待查') for l,ok in zip(['鎖骨高於前肋弧','前至後為鎖骨、靜脈、動脈','血管高於前肋弧'],order)))
  def order(r,t,ids,ys,labels_):
   for y in ys:
    pts=[cut(i,1,y) for i in ids]
    result='邊界不足' if not all(map(len,pts)) else ' → '.join(labels_[j] for j in sorted(range(len(ids)),key=lambda j:-mid(pts[j])[0]))
    if r==5 and all(map(len,pts)):
     result+=' ｜ '+('迷走神經較兩血管偏後' if mid(pts[2])[2]<min(mid(q)[2] for q in pts[:2]) else '迷走神經前後待查')
    add(r,t,'由外到內 · '+str(y),ids,1,y,result)
  order(5,0,[2359,1967,1376],[152,153.5,155,156],['頸內靜脈','總頸動脈','迷走神經'])
  v,f=mesh(1408);g=labels(v,f);parts=[obj(v,f[g[f[:,0]]==k]) for k in range(g.max()+1)]
  edges=[(a,b) for a in range(len(parts)) for b in range(a) if hit(parts[a],parts[b])]
  reach=set(g[v[:,1]>=147])
  for _ in parts:
   for a,b in edges:
    if {a,b}&reach:reach.update([a,b])
  ok=bool(reach&set(g[v[:,1]<=142]))
  add(7,0,'肩胛上神經 · 切跡',[1408,591,132],0,11.6,f'{len(parts)} 片 · {len(edges)} 對相交 · '+('可沿接觸追至下段，未證實纖維接續' if ok else '未見接續，待查'))
  for i,label in [(2245,'旋肱後動脈'),(1412,'腋神經')]:
   v,f=mesh(i);g=labels(v,f);ok=bool(set(g[v[:,0]<=15])&set(g[v[:,0]>=17]))
   add(8,1,label+' · 四邊孔',[2245,1412,1232,1234,1190,90],0,15,('同片跨越外側距 15 至 17' if ok else '未見同片跨越，待查')+('，舊起面 13 在物件外' if v[:,0].min()>13 else ''))
  order(20,0,[1502,2307,2481],[92,90,88,86],['股神經','股動脈','股靜脈'])
  for y in [89,89.5,90,90.5,91]:
   q=cut(1455,1,y);x=mid(q)[0];v,f=mesh(1325)
   a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
   d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
   s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d;t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
   z=(a[:,2]+s*u[:,2]+t*w[:,2])[(s>=0)&(t>=0)&(s+t<=1)]
   add(12,1,'尺神經淺支 · '+str(y),[1455,1325,102,88],1,y,'此處未穿到支持帶' if not len(z) else ('淺支位於支持帶掌側' if q[:,2].min()>z.max() else '淺支較深，待查' if q[:,2].max()<z.min() else '深度範圍重疊，待查'))
assert len(data)==28
json.dump(data,open('review145.json','w'),ensure_ascii=False)
with open('review145.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['區','主題索引','模型 0 原始 4 V12','側','核對','物件','軸','圖譜座標','結果'],*rows])
print(len(rows))
