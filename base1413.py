from routes1412 import *
for k,delta in json.load(open('update1412.json'))['edits'].items():
 i=int(k);v,f=src(i);v=v.copy();a=np.array(delta).reshape(-1,4);v[a[:,0].astype(int)]=a[:,1:]
 initial[i]=(v,f);L[i]=v.min(0);H[i]=v.max(0)
ob.cache_clear()
prev=list(csv.reader(open('review1412.csv',encoding='utf-8-sig')))[1:]
pending=[r for r in prev if int(r[10])]
assert len(pending)==27
if __name__=='__main__':
 for i in [2326,1969,1481,2327,1970,1480]:
  v,f=src(i);l=labels(v,f);rows=[]
  for c in set(l):
   p=section(v[:,[2,1,0]],f[l[f[:,0]]==c],-3)
   q=p[abs(p[:,2])>8]
   if len(q):rows.append((int(c),round(float(q[:,1].mean()),2),round(float(q[:,1].ptp() if hasattr(q[:,1],'ptp') else np.ptp(q[:,1])),1)))
  print(i,sorted(rows,key=lambda r:-r[1]))
 for i in [2121,2128,2129,2166,2213,2400,1455,1502,1375]:
  v,f=src(i)
  print(i,len(v),[(j,M[j][0])for j in sorted(touched(i,(v,f))) if j<1350 or 1900<j<2550])
