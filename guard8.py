"""V7 regression checks, whole-atlas screening and sagittal corridor samples."""
from rebuild import *
def save(n,rows):
 with open(n+'8.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
def scan(M):
 def load(n):return json.load(open(n+'.json'))
 orig={tuple(r[:2]):r[2:] for r in load('detailHits')}
 def apply(n):
  p=load(n);m=M.copy()
  for j,(v,f) in p['meshes'].items():
   j=int(j);m[j]=(*M[j][:2],np.reshape(v,(-1,3)).astype('f').astype(float),np.reshape(f,(-1,3)))
  h={k:v for k,v in orig.items() if all(str(j) not in p['meshes'] for j in k)}
  h.update({tuple(r[:2]):r[2:] for r in p['hits']})
  return m,h
 prev,H=apply('candidate');now,G=apply('candidate8')
 assert not G.keys()-H.keys() and not (H.keys()-G.keys())&orig.keys()
 follow=[];rows=[['ID1','ID2','結構一','結構二','V7樣點X','Y','Z','V8狀態','V8最短距離mm']]
 for a,b in sorted(H.keys()-orig.keys(),key=lambda k:(k not in G,k)):
  d=distance(obj(*now[a][2:]),obj(*now[b][2:]))*1710.5/180
  status='已分離' if (a,b) not in G else '預期接續' if a in (1386,1388) else '走向待辨' if a in (1403,1407) else '仍相交'
  follow.append([a,b,*H[a,b],status]);rows.append([a,b,M[a][0],M[b][0],*H[a,b],status,round(d,4)])
 assert len(follow)==44 and len(H)-len(G)==33
 save('follow',rows);json.dump(follow,open('follow8.json','w'),ensure_ascii=False)
 assert all(r[-1]=='1' for r in list(csv.reader(open('junctions8.csv')))[1:])
 assert all(r[-2]==r[-1] for r in list(csv.reader(open('components8.csv')))[1:])
 rows=[['ID','名稱','相對V7最大位移mm','法向偏轉超過90度面數','新增退化面數']]
 for i,(n,k,v,f) in enumerate(now):
  v0,f0=prev[i][2:]
  assert np.isfinite(v).all() and f.min()>=0 and f.max()<len(v) and np.array_equal(f0,f)
  def normals(u):
   a,b,c=u[f].transpose(1,0,2);return np.cross(b-a,c-a)
  a,b=normals(v0),normals(v)
  rows.append([i,n,round(np.linalg.norm(v-v0,axis=1).max()*1710.5/180,4),int(((a*b).sum(1)<0).sum()),int(((a.any(1))&(~b.any(1))).sum())])
 print([r for r in rows[1:] if r[-1] or r[-2]],max(r[2] for r in rows[1:]))
 save('mesh',rows)
 rows=[['骨ID','骨名','神經或血管ID','名稱','原版','V7','V8']]
 for pair in sorted(orig.keys()|H.keys()|G.keys()):
  i,j=sorted(pair,key=lambda i:M[i][1])
  if M[i][1]==0 and M[j][1] in (3,4,8,9,10,11):
   rows.append([i,M[i][0],j,M[j][0],*[int(pair in h) for h in (orig,H,G)]])
 print('bone',len(rows)-1,sum(r[-1] for r in rows[1:]))
 save('bone',rows)
 # Intersect an anterior-posterior line with triangle faces.
 def zrange(m,x,y):
  v,f=m[2:];a,b,c=v[f].transpose(1,0,2);u=b-a;w=c-a
  d=u[:,0]*w[:,1]-u[:,1]*w[:,0];d[abs(d)<1e-10]=np.nan
  s=((x-a[:,0])*w[:,1]-(y-a[:,1])*w[:,0])/d
  t=((y-a[:,1])*u[:,0]-(x-a[:,0])*u[:,1])/d
  keep=(s>=0)&(t>=0)&(s+t<=1)
  return (a[:,2]+s*u[:,2]+t*w[:,2])[keep]
 rows=[['版本','側','根片段','X','Y中點','Z後緣','Z前緣','中斜角肌前緣','前斜角肌後緣','局部前後順序']]
 for version,m in [('原版',M),('V7',prev),('V8',now)]:
  for side,i,j in [(1,1401,740),(-1,1400,741)]:
   v,f=m[i][2:];lab=labels(v,f)
   for k in range(5):
    tri=v[f[lab[f[:,0]]==k]];u=tri.reshape(-1,3);d=np.roll(tri,-1,axis=1).reshape(-1,3)-u
    for pos in np.arange(3,5.51,.25):
     x=side*pos
     t=np.divide(x-u[:,0],d[:,0],out=np.full(len(d),-1.),where=d[:,0]!=0)
     q=(u+t[:,None]*d)[(t>=0)&(t<=1)]
     if not len(q):continue
     y=(q[:,1].min()+q[:,1].max())/2
     a=zrange(m[j],x,y);b=zrange(m[j+2],x,y)
     front=min(a,default=None);back=max(b,default=None)
     lo,hi=min(q[:,2]),max(q[:,2])
     state='邊界不足' if not len(a) or not len(b) else '符合' if back<lo and hi<front else '需複核'
     rows.append([version,'左' if side==1 else '右',k+1,x,y,lo,hi,back,front,state])
  from collections import Counter
  print(version,Counter(r[-1] for r in rows if r[0]==version))
 save('corridor',rows)
if __name__=='__main__':scan(list(read('detail.bin')))
