from extra1410 import *
def contacts10(d):
 o={i:obj(*m) for i,m in d.items()};p={}
 for i,(v,f) in d.items():
  for j in set(near(v))|set(d):
   if j in d and j<=i:continue
   r=fcl.CollisionResult()
   if fcl.collide(o[i],o[j] if j in o else ob(j),fcl.CollisionRequest(num_max_contacts=10000,enable_contact=True),r):
    p[tuple(sorted((i,j)))]=[len(set(c.b1 for c in r.contacts)),r.contacts[0].pos.tolist()]
 return p
def save(d):
 a=contacts10({i:src(i) for i in d});b=contacts10(d)
 print('total',len(a),len(b),'new',b.keys()-a.keys(),'lost same',[p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]],flush=True)
 for p in a.keys()|b.keys():
  if p[1] in range(2825,2830) or p[0] in [1295,1296,228] or (p[0]<280 and p in b and b[p][0]>a.get(p,[0])[0]):print('contact',*p,a.get(p,[0])[0],b.get(p,[0])[0])
 def report(file,rows):
  with open(file,'w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows(rows)
 report('contacts1410.csv',[['甲','名稱','乙','名稱','舊相交面取樣','新相交面取樣']]+[[i,M[i][0],j,M[j][0],a.get((i,j),[0])[0],b.get((i,j),[0])[0]] for i,j in sorted(a.keys()|b.keys())])
 rows=[];spots=[]
 for r in records:
  j,i=int(r[1]),int(r[3]);m=d.get(i,src(i))
  st=scan(j,i,src(i));q=scan(j,i,m)
  point=st[5:] if st[2] else list(map(float,r[5:8]))
  coll=int(hit(ob(j),obj(*m)))
  state='未再檢出' if not coll and not q[2] else '仍有相交' if coll else '仍有骨內點'
  rows.append([*r[:5],*point,st[2],q[2],coll,state])
  spots.append([r[0],j,i,*point,st[2],q[2],state])
  print(j,i,st[2],q[2],coll)
 report('review1410.csv',[['區域','骨ID','骨','組織ID','組織','X','Y','Z','舊骨內點','新骨內點','新相交','結果'],*rows])
 print(Counter((r[0],r[-1]) for r in rows))
 json.dump(dict(spots=spots,meshes={i:[v.ravel().tolist(),f.ravel().tolist()] for i,(v,f) in d.items()},hits=[[i,j,*v[1]] for (i,j),v in b.items()]),open('update1410.json','w'),ensure_ascii=False)
