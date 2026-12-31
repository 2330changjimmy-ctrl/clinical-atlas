"""Bilateral V15.2 opt-in reconstruction. Does not replace shared15."""
from channels151 import *
from collections import Counter
from itertools import combinations
from fit151 import shear_split
patch={};roots={};imp=[];internal=[];records={};summary=[]
def table(name,header,rows):
 with open(name+'152.csv','w',encoding='utf-8-sig',newline='') as fp:
  csv.writer(fp).writerows([header,*rows])
def fmt(v,f):return [v.ravel().tolist(),f.ravel().tolist()]
def contacts_by_part(i,m,neighbors):
 v,f=m;g=labels(v,f);parts=[]
 for h in range(7):
  t=f[g[f[:,0]]==h];o=obj(v,t);hits=[]
  for j in sorted(neighbors):
   r=fcl.CollisionResult()
   if fcl.collide(o,orig(j),fcl.CollisionRequest(enable_contact=True),r):hits.append([i,j,*r.contacts[0].pos.tolist()])
  parts.append(dict(f=t.ravel().tolist(),hits=hits))
 return parts
for s in [1,-1]:
 i=1401 if s==1 else 1400
 v,f=refine(*raw[i][2:]);u,t=mesh[i];assert np.array_equal(f,t)
 g=labels(v,f);x=abs(v[:,0]);p=v.copy()
 for h,start,end in [(0,2.9,5.35),(1,1.9,5.55)]:
  w=np.interp(x,[start,start+.65,end-1.25,end],[0,1,1,0])*(g==h)
  p[:,1:]+=w[:,None]*(u-v)[:,1:]
 p=p.astype('f').astype(float)
 for a,b in combinations(range(7),2):
  ta,tb=[f[g[f[:,0]]==h] for h in (a,b)]
  before,after=[int(hit(obj(q,ta),obj(q,tb)))for q in (v,p)]
  internal.append([i,a+1,b+1,before,after])
  if after!=before:print('internal',internal[-1])
 mesh[i]=(p,f)
 for j,dx,dz in [(1538,0,-.3),(2289,.4,.4)]:
  k=j if s==1 else mirror[j]
  levels=[6.11,6.7,9.2,11.5]
  q,t=shear_split(*raw[k][2:],levels)
  q[:,[0,2]]+=np.interp(q[:,1],levels,[0,1,1,0])[:,None]*[dx*s,dz]
  mesh[k]=q.astype('f').astype(float),t
ids=[1401,1400,1538,1531,2289,2287]
old,new=check(ids)
for i in ids:
 v,f=mesh[i];assert np.isfinite(v).all() and labels(v,f).max()==labels(*raw[i][2:]).max()
 patch[i]=fmt(v,f)
 if i in (1400,1401):roots[i]=dict(parts=contacts_by_part(i,mesh[i],{j for k in new if i in k for j in k if j!=i}),order={})
for i,j in sorted(old.keys()|new.keys()):
 imp.append([i,raw[i][0],j,raw[j][0],int((i,j) in old),int((i,j) in new)])
for key,targets,changed in [(*groups[0][:2],[1401]),(*groups[-1][:2],[1538,2289])]:
 for s,side in [(1,'左'),(-1,'右')]:
  start=len(rows)
  for mode in (0,1):review(key,targets,changed,s,mode)
  region=rows[start:]
  for name in dict.fromkeys(r[3]for r in region):
   row=[key,side,name]
   for mode in (0,1):
    rr=[r for r in region if r[3]==name and r[2]==mode]
    c=Counter(r[7] for r in rr);cnt=[c[l] for l in ['符合','待查','缺界']];row.extend(cnt)
   summary.append(row)
   if key=='6-0' and name not in ('片段 6','片段 7'):roots[1401 if s==1 else 1400]['order'][name]=cnt
   pool=next(a for l in ('待查','符合','缺界') if (a:=[r for r in rr if r[7]==l]))
   _,_,_,_,focus,axis,pos,state,n=pool[len(pool)//2]
   records.setdefault(key+'_'+str(s),[]).append([name,list(map(int,focus.split())),'XYZ'.index(axis),pos,state,n,cnt])
   if side=='左':print(row)
table('summary',['區域','側別','關係','共用符合','共用待查','共用缺界','試調符合','試調待查','試調缺界'],summary)
table('sections',['區域','側別','0共用 1試調','關係','ID','軸','座標','結果','片段'],rows)
table('branches',['區域','側別','0共用 1試調','片段','相交'],changes)
table('internal',['ID','片段','片段','共用','試調'],internal)
table('impact',['A','名稱','B','名稱','共用','試調'],imp)
json.dump(dict(meshes=patch,hits=[[i,j,*p]for (i,j),(n,p)in new.items()],roots=roots,records=records),open('trial152.json','w'),ensure_ascii=False,separators=(',',':'))
