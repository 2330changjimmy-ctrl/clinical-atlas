from neuro147 import *
edits=models()
bones=[i for i,m in enumerate(M) if m[1]==0]
targets=[i for i,m in enumerate(M) if m[1] in (3,4)]
print(len(bones),len(targets),flush=True)
rows=[]
for b in bones:
 for i in targets:
  v,f=edits.get(i,M[i][2:])
  if not ((L[b]<=H[i]+(2 if i in edits else 0))&(H[b]>=L[i]-(2 if i in edits else 0))).all():continue
  coll=hit(O(b),obj(v,f) if i in edits else O(i))
  q=v[((v>L[b])&(v<H[b])).all(1)]
  if len(q)>12:q=q[np.linspace(0,len(q)-1,12,dtype=int)]
  inside=0;pt=[]
  for p in q:
   for axes in ([0,1,2],[1,2,0],[2,0,1]):
    x,y,z=p[axes]
    if (ray((None,0,M[b][2][:,axes],M[b][3]),x,y)>z).sum()%2==0:break
   else:
    inside+=1;pt=p.round(4).tolist()
  if coll or inside:
   rows.append([b,M[b][0],i,M[i][0],M[i][1],int(coll),len(q),inside,*pt])
print(Counter((r[5],bool(r[7])) for r in rows))
with open('bones147.csv','w',encoding='utf-8-sig',newline='') as out:csv.writer(out).writerows([['骨系統ID','名稱','神經血管ID','名稱','3神經4心血管','面相交','取樣數','三向奇數','樣本X','Y','Z'],*[r if len(r)>8 else r+['']*3 for r in rows]])
