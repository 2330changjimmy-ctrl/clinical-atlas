from base1414 import *
def wallray(i,y,z,s):
 v,f=src(i);return np.sort(ray([None,None,v[:,[1,2,0]],f],y,z)*s)
out=[['側','推定肋位','片段','Z','輪廓','X','Y','身分線索','外肋間肌X','內肋間肌X','最內肋間肌X','神經中心層次','閉環']]
summary=[]
for side,ids,s,j in [('左',pairs[0],1,0),('右',pairs[1],-1,1)]:
 for c in range(9):
  meshes=[]
  for i in ids:
   v,f=src(i);meshes.append((v,f[labels(v,f)[f[:,0]]==c]))
  counts=Counter()
  for z in np.arange(-6.05,6.06,.25):
   vein,art,nerve=[list(contours(v,f,z))for v,f in meshes]
   if not nerve:continue
   if len(nerve)>1:counts['multiple']+=1
   ref=art[0][0].mean(0) if len(art)==1 and art[0][1] else None
   if ref is not None:nerve.sort(key=lambda q:np.linalg.norm(q[0].mean(0)-ref))
   for k,(pts,loop) in enumerate(nerve):
    x,y,_=pts.mean(0)
    tag='未定' if ref is None or not loop else '主束候選' if k==0 else '分離輪廓待辨'
    rays=[wallray(m+j,y,z,s)for m in (1273,1277,1275)]
    ex,inner,deep=rays
    state='邊界不足'
    if all(len(r)==2 for r in rays) and ex.mean()>inner.mean()>deep.mean():
     state='內與最內之間' if deep.max()<s*x<inner.min() else '投影落在肌內' if any(r.min()<=s*x<=r.max() for r in rays) else '層次待核'
    if tag=='主束候選':counts['main']+=1;counts[state]+=1
    counts['extra']+=k>0
    out.append([side,c+3,c,z,k,x,y,tag,*[' / '.join(str(round(a,4))for a in r)for r in rays],state,int(loop)])
  summary.append([counts[a] for a in ['main','內與最內之間','投影落在肌內','層次待核','邊界不足','multiple','extra']])
  print(side,c,summary[-1])
write14('ribs',out)
json.dump(summary,open('.work1410/ribs14.json','w'))
