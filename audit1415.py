"""V14.15 regional profiles, using the published V14.14 geometry."""
from base1414 import *
from functools import lru_cache
for k,delta in json.load(open('update1414.json'))['edits'].items():
 i=int(k);v,f=src(i);v=v.copy();a=np.array(delta).reshape(-1,4);v[a[:,0].astype(int)]=a[:,1:]
 initial[i]=(v,f);L[i]=v.min(0);H[i]=v.max(0)
ob.cache_clear()
rows=[]
def log(group,i,p,refs,state,detail=''):
 rows.append([group,'左' if p[0]>0 else '右',i,M[i][0],*np.round(p,5),' '.join(map(str,refs)),state,detail])
def read(name):
 return list(csv.reader(open(name+'1414.csv',encoding='utf-8-sig')))[1:]
def hits(i,x,y,axis=2):
 v,f=src(i);order=[0,1,2] if axis==2 else [1,2,0]
 q=ray([None,None,v[:,order],f],x,y)
 return np.unique(np.round(q,6))
@lru_cache(None)
def edge(i,z):
 v,f=src(i);p=section(v[:,[2,1,0]],f,z)
 return p[abs(p[:,2])>7,1]
bones=[226,218,214,224,222,204,210,212,206,208]
for side,n,c,z,k,x,y,tag,*tail in read('ribs'):
 j=int(side=='右');c=int(c);x,y,z=map(float,(x,y,z))
 a,b=[i+j for i in bones[c:c+2]]
 u,d=edge(a,z),edge(b,z)
 state='肋界不足';detail=''
 if len(u) and len(d) and min(u)>max(d):
  top,bot=min(u),max(d);detail=f'上肋下緣 {top:.4f} 下肋上緣 {bot:.4f}'
  state='超出肋間投影' if not bot<y<top else '靠上肋下緣' if top-y<y-bot else '靠下肋上緣'
 log('肋緣',1481-j,[x,y,z],[a,b],state,tag+' '+tail[-2]+' '+detail)
 # Recheck internal and innermost independently of outer layer
 inn,deep=[hits(i+j,y,z,0)*(-1 if j else 1) for i in (1277,1275)]
 layer='無單一夾層'
 if len(inn)==len(deep)==2 and min(inn)>max(deep):
  layer='層間' if max(deep)<abs(x)<min(inn) else '偏外或觸界' if abs(x)>=min(inn) else '偏內或觸界'
 log('肋肌',1481-j,[x,y,z],[1277+j,1275+j],layer,tag+' '+state)
for version,i,name,x,k,y,z,closedring,*rest in read('arches'):
 if version!='14.14' or closedring!='1':continue
 x,y,z=map(float,(x,y,z));i=int(i);j=int(x<0)
 for g,ids in [('指屈肌',[1142,1154,1158]),('掌側韌帶',[505,517,519,521,523,525,553])]:
  ids=[a+j for a in ids];refs=[];q=[]
  for a in ids:
   r=hits(a,x,y)
   if len(r):refs.append(a);q.extend(r)
  state='無同線參考' if not q else '掌側' if z>max(q) else '背側' if z<min(q) else '落在前後範圍'
  log(g,i,[x,y,z],refs,state,str([float(min(q)),float(max(q))]) if q else '')
def slices(i,start,end):
 v,f=src(i)
 for y in np.arange(start+.013,end,.125):
  p=section(v[:,[1,0,2]],f,y)
  if len(p):yield y,p[:,1:]
def center(p):return (p.min(0)+p.max(0))/2
for j in range(2):
 m=1295+j
 for b in [228]+[i+j for i in (241,249,237,233,245,243)]:
  p=contacts(src(m),b)
  log('胸橫肌附著區',m,p.mean(0) if len(p) else src(m)[0].mean(0),[b],'表面相交' if len(p) else '未見面交',M[b][0]+' '+(str(np.round([min(p[:,1]),max(p[:,1])],3)) if len(p) else '座標為肌肉平均點'))
 for i in [2166+3*j,2319+2*j]:
  for y,p in slices(i,132,143):
   x,z=center(p);b,t=hits(228,x,y),hits(m,x,y)
   state='邊界不足'
   if len(b)==len(t)==2:
    state='骨肌重疊' if b.min()<=t.max() else '全截面前後跨度可容' if t.max()<min(p[:,1]) and max(p[:,1])<b.min() else '超出間隙'
   log('胸骨後通道',i,[x,y,z],[228,m],state,str([b.tolist(),t.tolist()]))
 for i in [2129-j*7,2128-j*7]:
  for p in src(i)[0]:
   if abs(p[0])<4:continue
   x,y,z=p
   q=[(a,hits(a,y,z,0)*(-1 if j else 1)) for a in [154+j,141]]
   q=[(a,np.sort(r[r>0])) for a,r in q if any(r>0)]
   state='邊界不唯一'
   if len(q)==1 and len(q[0][1])==2:
    u,w=q[0][1];state='內板內側' if abs(x)<u else '骨板範圍' if abs(x)<=w else '外板外側'
   if state=='骨板範圍':
    b=q[0][0];votes=[]
    for order in ([0,1,2],[0,2,1]):
     v,f=src(b);t=p[order];r=np.unique(np.round(ray([None,None,v[:,order],f],*t[:2]),6))
     votes.append('奇數' if len(r)%2 else '內' if sum(r<t[2])%2 else '外')
    log('顱骨三向',i,p,[b],'三向一致' if votes==['內','內'] else '另核','前後、上下 '+str(votes))
   log('顱骨側壁',i,p,[a for a,r in q],state,str([r.tolist() for a,r in q]))
 trunk,sh,dp=(1459,1453,1457) if j else (1463,1455,1461)
 for a,b in [(trunk,sh),(sh,dp),(trunk,dp)]:
  p=contacts(src(a),b)
  log('尺神經接點',a,p.mean(0) if len(p) else src(a)[0][src(a)[0][:,1].argmin()],[b],'面交' if len(p) else '無面交',M[b][0]+('' if len(p) else ' 座標為主幹最低點'))
 for y,p in slices(sh,88.7,89.43):
  d=section(src(dp)[0][:,[1,0,2]],src(dp)[1],y)
  if len(d):
   x,z=center(p)
   log('尺神經深淺',sh,[x,y,z],[dp],'淺支偏掌側' if z>center(d[:,1:])[1] else '淺支未偏掌側','深支中心 '+str(center(d[:,1:])))
 for group,i,a,b,start,end in [('迷走神經',1376-j,1967-3*j,2359-j,149,157),('股神經',1502-2*j,2307-2*j,2481-3*j,90,94.5)]:
  for y,p in slices(i,start,end):
   x,z=center(p);refs=[a,b];r=[]
   for h in refs:
    v,f=src(h);t=section(v[:,[1,0,2]],f,y)
    if len(t):r.append(center(t[:,1:]))
   state='缺參照'
   if len(r)==2:
    (ax,az),(vx,vz)=r
    if group=='迷走神經':state=('兩者之間' if min(ax,vx)<x<max(ax,vx) else '偏內' if abs(x)<min(abs(ax),abs(vx)) else '偏外')+('且偏後' if z<min(az,vz) else '未同時偏後')
    else:state='神經動脈靜脈由外向內' if abs(x)>abs(ax)>abs(vx) else '排列待核'
   log(group,i,[x,y,z],refs,state,str(np.round(r,4).tolist()))
with open('audit1415.csv','w',encoding='utf-8-sig',newline='') as fp:
 csv.writer(fp).writerows([['分組','側','ID','名稱','X','Y','Z','參照ID','位置判讀','說明'],*rows])
for g in dict.fromkeys(r[0] for r in rows):
 print(g,Counter(r[8] for r in rows if r[0]==g))
