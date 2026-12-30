from base1414 import *
def verify(d):
 a=contacts10({i:src(i) for i in d});b=contacts10(d)
 print('total',len(a),len(b),'new',b.keys()-a.keys(),'lost same',[p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]],flush=True)
 for p in a.keys()|b.keys():
  if p[1] in range(2825,2830) or p[0] in [1295,1296,228] or (p[0]<280 and p in b and b[p][0]>a.get(p,[0])[0]):print('contact',*p,a.get(p,[0])[0],b.get(p,[0])[0])
 def report(file,rows):
  with open(file,'w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows(rows)
 report('contacts1414.csv',[['甲','名稱','乙','名稱','舊相交面取樣','新相交面取樣']]+[[i,M[i][0],j,M[j][0],a.get((i,j),[0])[0],b.get((i,j),[0])[0]] for i,j in sorted(a.keys()|b.keys())])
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
 report('review1414.csv',[['區域','骨ID','骨','組織ID','組織','X','Y','Z','舊骨內點','新骨內點','新相交','結果'],*rows])
 print(Counter((r[0],r[-1]) for r in rows))
 assert not b.keys()-a.keys()
 assert not [p for p in a.keys()-b.keys() if M[p[0]][1]==M[p[1]][1]]
 assert all(r[9]<=r[8] and r[10]<=int(old[10]) for r,old in zip(rows,list(csv.reader(open('review1413.csv',encoding='utf-8-sig')))[1:]))
 edits={}
 for i,(v,f) in d.items():
  t=src(i)[0];ix=np.flatnonzero((t!=v).any(1))
  assert (normal(v,f)*normal(t,f)).sum(1).min()>=0
  edits[i]=np.column_stack([ix,v[ix]]).ravel().tolist()
 json.dump(dict(stats=[r[8:] for r in rows],edits=edits,hits=[[i,j,*v[1]] for (i,j),v in b.items()]),open('update1414.json','w'),ensure_ascii=False)
d=read_cache('fit14')
print(list(d))
verify(d)
data=json.load(open('update1414.json'))
data['ribs']=json.load(open('.work1410/ribs14.json'))
json.dump(data,open('update1414.json','w'),ensure_ascii=False)
for i,b in [(2129,798),(2232,82),(2229,83)]:
 assert not sum(risk(d[i],b))
for i,b in [(2232,2227),(2229,2225)]:
 assert 0<count(d[i],b)<=count(src(i),b)
