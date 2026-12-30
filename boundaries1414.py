from base1414 import *
def span(i,x,y):
 z=np.sort(ray(M[i],x,y));z=z[np.r_[True,np.diff(z)>.00001]] if len(z) else z
 return z
rows=[['側','高度Y','偏移','胸骨交點數','胸橫肌交點數','後緣Z','肌前緣Z','間隙','判讀']]
for i,j,s in [(2166,1295,1),(2169,1296,-1)]:
 v,f=src(i)
 for y in np.arange(132,142.1,.25):
  a=section(v[:,[1,0,2]],f,y)
  for dx in [0,.15,.3,.45,.6]:
   x=a[:,1].mean()+s*dx;b=span(228,x,y);m=span(j,x,y)
   gap='';status='未同時截到'
   if len(b) and len(m):
    if len(b)!=2 or len(m)!=2:status='多重或奇數交點'
    else:
     gap=b.min()-m.max()
     status='邊界重疊' if gap<=0 else '小於動脈取樣徑' if gap<np.ptp(a[:,2]) else '前後寬度足夠'
   rows.append(['左' if s>0 else '右',y,dx,len(b),len(m),min(b,default=''),max(m,default=''),gap,status])
write14('sternum',rows);print(Counter(r[-1]for r in rows[1:]))
for i in [1295,1296]:
 print(i,closed(i),closed(228),risk(src(i),228),risk(src(228),i))
# Segment contacts by connected component. Inter-object contact alone is not continuity.
rows=[['ID','名稱','片段','頂點','Y下界','Y上界','鄰近ID','鄰近名稱','相交三角面','接觸Y下界','接觸Y上界']]
for i in [1375,1376,1459,1463,1453,1455,1457,1461,1469,1475,1500,1502,1487,1493,1498,1499]:
 v,f=src(i);l=labels(v,f)
 ids=sorted(j for j in touched(i,(v,f)) if 700<=j<1560 or 1950<=j<=2550 or j<280)
 for c in np.unique(l[f]):
  ff=f[l[f[:,0]]==c];verts=v[l==c];a=[i,M[i][0],c,len(verts),min(verts[:,1]),max(verts[:,1])]
  found=False
  for j in set(near(verts))&set(ids):
   p=contacts((v,ff),j)
   if not len(p):continue
   found=True;rows.append([*a,j,M[j][0],count((v,ff),j),min(p[:,1]),max(p[:,1])])
  if not found:rows.append([*a,'','',0,'',''])
write14('nerve',rows)
for i,m in enumerate(M):
 if re.search('laryng|pharyngeal branch|cardiac branch|oesophageal plexus|esophageal plexus|vagus',m[0],re.I) and 1350<=i<=1600:print(i,m[0])
