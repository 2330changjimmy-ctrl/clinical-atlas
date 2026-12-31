from base1420 import *
def verify(d):
 a=contacts10({i:src(i) for i in d});b=contacts10(d)
 print('total',len(a),len(b),'new',b.keys()-a.keys(),'lost same',[p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]],flush=True)
 for p in a.keys()|b.keys():
  if p[1] in range(2825,2830) or p[0] in [1295,1296,228] or (p[0]<280 and p in b and b[p][0]>a.get(p,[0])[0]):print('contact',*p,a.get(p,[0])[0],b.get(p,[0])[0])
 def report(file,rows):
  with open(file,'w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows(rows)
 report('contacts1420.csv',[['甲','名稱','乙','名稱','舊相交面取樣','新相交面取樣']]+[[i,M[i][0],j,M[j][0],a.get((i,j),[0])[0],b.get((i,j),[0])[0]] for i,j in sorted(a.keys()|b.keys())])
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
 report('review1420.csv',[['區域','骨ID','骨','組織ID','組織','X','Y','Z','舊骨內點','新骨內點','新相交','結果'],*rows])
 print(Counter((r[0],r[-1]) for r in rows))
 assert not b.keys()-a.keys()
 assert not [p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]]
 assert all(r[9]<=r[8] and r[10]<=int(old[10]) for r,old in zip(rows,list(csv.reader(open('review1414.csv',encoding='utf-8-sig')))[1:]))
 edits={}
 for i,(v,f) in d.items():
  t=src(i)[0];ix=np.flatnonzero((t!=v).any(1))
  assert (normal(v,f)*normal(t,f)).sum(1).min()>=0
  edits[i]=np.column_stack([ix,v[ix]]).ravel().tolist()
 json.dump(dict(stats=[r[8:] for r in rows],edits=edits,hits=[[i,j,*v[1]] for (i,j),v in b.items()]),open('update1420.json','w'),ensure_ascii=False)
d=read_cache('batch20')
d.update(read_cache('extra20'))
d.update(read_cache('back20'))
d.update(read_cache('channel20'))
d.update(read_cache('palm20'))
d={i:m for i,m in d.items() if np.any(src(i)[0]!=m[0])}
for i,m in d.items():
 print(i,profile(i,src(i)),profile(i,m),flush=True)
 assert safe(src(i)[0],*m)
verify(d)
# Confirm piece-to-piece links in multi-component nerves, not just object contacts.
def adjacency(m):
 v,f=m;l=labels(v,f);ids=np.unique(l[f]);o=[obj(v,f[l[f[:,0]]==c]) for c in ids]
 return {(a,b)for a,b in itertools.combinations(range(len(o)),2)if hit(o[a],o[b])}
for i in [1375,1376]:
 if i in d:
  a,b=adjacency(src(i)),adjacency(d[i]);print('piece edges',i,len(a),len(b),a-b,b-a)
  assert a==b
for i in [1295,1296]:
 if i in d:
  for m in (src(i),d[i]):
   print(i,'sternum',risk(m,228), 'backwards',sum(depth(228,m[0])>0))
  print('delta bounds',(d[i][0]-src(i)[0]).min(0),(d[i][0]-src(i)[0]).max(0))
for r in list(csv.reader(open('contacts1420.csv',encoding='utf-8-sig')))[1:]:
 if int(r[4])<int(r[5]) or int(r[5])==0:print('check',r)
