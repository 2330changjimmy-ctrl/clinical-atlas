"""V15 shared atlas. Slice coordinates are in model space, not patient measurements."""
from integrate15 import *
from rebuild import labels
mirror={a:b for a,b,t,s in data('registry')['relations'] if s=='名稱配對'}
for k,(v,f) in data('shared15')['meshes'].items():
 i=int(k);raw[i]=(*raw[i][:2],np.reshape(v,(-1,3)),np.reshape(f,(-1,3)))
def section(m,a,p):
 v,f=m;t=v[f];u=t.reshape(-1,3);d=np.roll(t,-1,axis=1).reshape(-1,3)-u
 h=np.divide(p-u[:,a],d[:,a],out=np.full(len(u),-1.),where=d[:,a]!=0)
 return (u+h[:,None]*d)[(h>=0)&(h<1)]
def mid(q):return (q.min(0)+q.max(0))/2
def ray(m,x,y):
 v,f=m[2:];a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
 d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
 s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d
 t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
 return (a[:,2]+s*u[:,2]+t*w[:,2])[(s>=0)&(t>=0)&(s+t<=1)]
groups=[
 ('6-0',[740,742,1401,1387,1393,1397,1968,2413], [1401,1387,1393,1397,1968,2413]),
 ('5-0',[2359,1967,1376],[1376]),
 ('12-1',[1463,1455,1461,2231,1325,102,88],[1455,1475]),
 ('20-0',[691,1502,2307,2481],[1502,1499,1493,1494]),
 ('23-0',[1299,1070,1064,2289,2465,1538,1066,66,58],[1538,1541,1542])]
out={};rows=[];changes=[]
def review(key,ids,changed,sign,trial):
 def ID(i):return i if sign==1 else mirror[i]
 def get(i):
  j=ID(i)
  return mesh[j] if trial and i in changed else raw[j][2:]
 def cut(i,y):return section(get(i),1,y)
 def X(i,y):return mid(cut(i,y))[0]*sign
 def Z(i,y):return mid(cut(i,y))[2]
 def touches(i,j):return hit(obj(*get(i)),obj(*get(j)))
 side='左' if sign==1 else '右'
 def add(name,focus,axis,p,value,n=0):
  if isinstance(value,(bool,np.bool_)):value='符合' if value else '待查'
  if value==None:value='缺界'
  p=round(float(p),4)
  rows.append([key,side,trial,name,' '.join(map(str,map(ID,focus))),'XYZ'[axis],p,value,n])
  out.setdefault(key+'_'+str(sign),{}).setdefault(name,[]).append([p,value,n])
 if key=='6-0':
  v,f=get(1401);g=labels(v,f)
  assert g.max()==6
  for h in range(9):
   i=1401 if h<7 else [1968,2413][h-7]
   m=(v,f[g[f[:,0]]==h]) if h<7 else get(i)
   title='片段 '+str(h+1) if h<7 else ['鎖骨下動脈','鎖骨下靜脈'][h-7]
   if h<7:
    o=obj(*m)
    changes.append([key,side,trial,title,'、'.join(name for j,name in zip(ids[:2]+ids[3:6],['前斜角肌','中斜角肌','上幹','中幹','下幹']) if hit(o,obj(*get(j)))) or '無'])
   for x in np.arange(2.4,5.51,.1)*sign:
    q=section(m,0,x)
    if not len(q):continue
    y=mid(q)[1];a,b=[ray(raw[ID(j)],x,y) for j in ids[:2]]
    lo,hi=q[:,2].min(),q[:,2].max()
    ok=None
    if len(a) and h==8:ok=lo>max(a)
    elif len(a) and len(b):ok=max(b)<lo and hi<min(a)
    add(title,[740,742,i],0,x,ok,h+1 if h<7 else 0)
 if key=='5-0':
  for y in np.arange(151,156.1,.25):
   j,a,n=ids
   full=all(len(cut(i,y)) for i in ids)
   add('迷走神經在兩血管之間',ids,1,y,X(j,y)>X(n,y)>X(a,y) if full else None)
   add('迷走神經偏後',ids,1,y,Z(n,y)<min(Z(j,y),Z(a,y)) if full else None)
 if key=='12-1':
  for i,j in [(1463,1455),(1463,1461),(1455,1461)]:
   changes.append([key,side,trial,str(ID(i))+' / '+str(ID(j)),'表面相交' if touches(i,j) else '未見相交'])
  for y in np.arange(88.8,93.41,.1):
   i=1455 if len(cut(1455,y)) else 1463
   q=cut(i,y)
   if not len(q):continue
   z=ray(raw[ID(1325)],mid(q)[0],y)
   add(('淺支' if i==1455 else '主幹')+'在屈肌支持帶掌側',[i,1325,102,88],1,y,min(q[:,2])>max(z) if len(z) else None)
   if len(cut(2231,y)):add('尺動脈偏橈側',[i,2231],1,y,X(2231,y)>X(i,y))
   if len(cut(1461,y)):add('深支較淺支偏背側',[1455,1461],1,y,Z(1461,y)<Z(1455,y))
 if key=='20-0':
  for y in np.arange(86,94.1,.25):
   q=cut(1502,y)
   z=ray(raw[ID(691)],mid(q)[0],y)
   add('股神經在腹股溝韌帶深面',[1502,691],1,y,max(q[:,2])<min(z) if len(z) else None)
   if y<=92:add('外至內為神經、動脈、靜脈',ids,1,y,X(1502,y)>X(2307,y)>X(2481,y) if all(len(cut(i,y)) for i in ids[1:]) else None)
 if key=='23-0':
  for y in np.arange(6.3,9.21,.1):
   q=cut(1299,y)
   # Orient the fitted retinacular axis towards anterior. Use its tangent to rank structures.
   t=np.linalg.svd(q[:,[0,2]]-q[:,[0,2]].mean(0),full_matrices=False)[2][0];t*=np.sign(t[1])
   def rank(i):return mid(cut(i,y))[[0,2]]@t
   for a,b,label in [(1070,1064,'脛後肌在屈趾長肌前'),(1064,2289,'屈趾長肌在動脈前'),(2289,1538,'動脈在脛神經前'),(2465,1538,'伴行靜脈在脛神經前'),(1538,1066,'脛神經在屈拇長肌前')]:
    add(label,[a,b,1299],1,y,rank(a)>rank(b) if len(cut(a,y)) and len(cut(b,y)) else None)
   for i,name in [(2289,'脛後動脈'),(2465,'脛後靜脈'),(1538,'脛神經')]:
    v,f=get(1299);c=cut(i,y)
    if not len(c):continue
    z=ray((0,0,v[:,[2,1,0]],f),mid(c)[2],y)*sign
    add(name+'在支持帶深面',[i,1299],1,y,min(c[:,0]*sign)>max(z) if len(z) else None)
if __name__=='__main__':
 for group in groups:
  for s in [1,-1]:
   for trial in [0,1]:review(*group,s,trial)
 from collections import Counter
 def save(filename,header,body):
  with open(filename+'.csv','w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows([header,*body])
 save('sections151',['主題','側別','0共用 1局部候選','檢查','ID','軸','圖譜座標','方向初篩','片段'],rows)
 save('branches151',['主題','側別','0共用 1局部候選','配對或片段','相交紀錄'],changes)
 out={}
 summary=[]
 for key,ids,changed in groups:
  for s,side in [(1,'左'),(-1,'右')]:
   for title in dict.fromkeys(r[3] for r in rows if r[:2]==[key,side]):
    row=[key,side,title]
    for mode in (0,1):
     matching=[r for r in rows if r[:4]==[key,side,mode,title]]
     stat=Counter(r[7] for r in matching);counts=[stat[k] for k in ('符合','待查','缺界')];row.extend(counts)
     if not mode and matching:
      subset=next(a for k in ['待查','符合','缺界'] if (a:=[r for r in matching if r[7]==k]))
      _,_,_,_,focus,axis,p,state,n=subset[len(subset)//2]
      out.setdefault(key+'_'+str(s),[]).append([title,list(map(int,focus.split())),'XYZ'.index(axis),p,state,n,counts])
    summary.append(row)
 save('summary151',['主題','側別','方向初篩','共用符合','共用待查','共用缺界','候選符合','候選待查','候選缺界'],summary)
 json.dump(out,open('channels151.json','w'),ensure_ascii=False)
 impact=[]
 for key,ids,changed in groups:
  ix=[j for i in changed for j in (i,mirror[i])]
  old,new=check(ix)
  for a,b in sorted(old.keys()|new.keys()):
   impact.append([key,a,raw[a][0],b,raw[b][0],old.get((a,b),[0])[0],new.get((a,b),[0])[0],'新增' if (a,b) not in old else '解除' if (a,b) not in new else '保留'])
 save('impact151',['區域','A','名稱','B','名稱','共用相交面數','候選相交面數','配對變化'],impact)
