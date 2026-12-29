from bundles1413 import *
def verify(d):
 a=contacts10({i:src(i) for i in d});b=contacts10(d)
 print('total',len(a),len(b),'new',b.keys()-a.keys(),'lost same',[p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]],flush=True)
 for p in a.keys()|b.keys():
  if p[1] in range(2825,2830) or p[0] in [1295,1296,228] or (p[0]<280 and p in b and b[p][0]>a.get(p,[0])[0]):print('contact',*p,a.get(p,[0])[0],b.get(p,[0])[0])
 def report(file,rows):
  with open(file,'w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows(rows)
 report('contacts1413.csv',[['甲','名稱','乙','名稱','舊相交面取樣','新相交面取樣']]+[[i,M[i][0],j,M[j][0],a.get((i,j),[0])[0],b.get((i,j),[0])[0]] for i,j in sorted(a.keys()|b.keys())])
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
 report('review1413.csv',[['區域','骨ID','骨','組織ID','組織','X','Y','Z','舊骨內點','新骨內點','新相交','結果'],*rows])
 print(Counter((r[0],r[-1]) for r in rows))
 assert not b.keys()-a.keys()
 assert not [p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]]
 assert all(r[9]<=r[8] and r[10]<=int(old[10]) for r,old in zip(rows,list(csv.reader(open('review1412.csv',encoding='utf-8-sig')))[1:]))
 edits={}
 for i,(v,f) in d.items():
  t=src(i)[0];ix=np.flatnonzero((t!=v).any(1))
  assert (normal(v,f)*normal(t,f)).sum(1).min()>=0
  edits[i]=np.column_stack([ix,v[ix]]).ravel().tolist()
 json.dump(dict(stats=[r[8:] for r in rows],edits=edits,hits=[[i,j,*v[1]] for (i,j),v in b.items()]),open('update1413.json','w'),ensure_ascii=False)
d=read_cache('rib13')|read_cache('anchor13')|read_cache('neuro13')
d={i:m for i,m in d.items() if not np.array_equal(m[0],src(i)[0])}
print(list(d))
cache('final13',d)
verify(d)
report(d)
data=json.load(open('update1413.json'))
data['bundles']=[]
for side,ids in zip(['左','右'],pairs):
 for c in range(9):
  v,f=src(ids[1]);p=section(v[:,[2,1,0]],f[labels(v,f)[f[:,0]]==c],-3)
  p=p[abs(p[:,2])>8].mean(0)
  scores=[score(*(sample(m.get(i,src(i)),c) for i in ids))[:2] for m in [{},d]]
  data['bundles'].append([abs(p[2]),p[1],*scores])
json.dump(data,open('update1413.json','w'),ensure_ascii=False)
