"""Run from the repository root. Keep V7 artifacts immutable."""
import json, os, shutil, tempfile, csv
from pathlib import Path
import numpy as np
import rebuild as rb, junctions, regional
root=Path(__file__).resolve().parent
extra=[
 ('顳顎關節盤與咀嚼肌',[(465,164),(465,158),(463,465),(796,465),(788,164),(798,164)]),
 ('顱神經與腮腺',[(1353,1361),(1353,1357),(1357,1363),(1363,164),(1367,2783),(1367,788)]),
 ('枕下與椎動脈',[(876,252),(878,251),(880,252),(882,251),(2164,251),(2164,252),(2164,880)]),
 ('頸動脈與迷走神經',[(1376,2359),(1376,2140),(2359,2140),(1967,2140),(1967,2074),(2375,752)]),
 ('臂叢側支與後束',[(1406,742),(1407,742),(1408,740),(1409,705),(1388,1413),(1395,1413),(1399,1413),(1413,1433),(1413,1412)])]
def adjust(M):
 out={}
 source=json.loads((root/'candidate.json').read_text())['meshes']
 for i,(v,f) in source.items():
  i=int(i);out[i]=np.reshape(v,(-1,3));M[i]=(*M[i][:3],np.reshape(f,(-1,3)))
 for line in (root/'steps8.jsonl').read_text().splitlines():
  i,ax,t,width,d=json.loads(line);v=out.get(i,M[i][2])
  w=np.maximum(0,1-((abs(v[:,ax])-t)/width)**2)**2
  if i in (1400,1401):w*=rb.labels(v,M[i][3])==3
  d[0]*=1 if v[:,0].mean()>0 else -1
  out[i]=(v+w[:,None]*d).round(5).astype('f').astype(float)
  out[i][w==0]=v[w==0]
 # Keep the normal of every altered triangle in the same hemisphere as V7.
 for i in (1405,1409,2176,2177,2178,2179):
  v=out[i];f=M[i][3]
  old=np.reshape(source[str(i)][0],(-1,3)) if str(i) in source else M[i][2]
  a,b,c=old[f].transpose(1,0,2);n=np.cross(b-a,c-a)
  length=np.linalg.norm(n,axis=1);n/=np.maximum(length[:,None],1e-15)
  for _ in range(150):
   a,b,c=v[f].transpose(1,0,2)
   deficit=.22*length-(np.cross(b-a,c-a)*n).sum(1)
   bad=np.flatnonzero(deficit>1e-9)
   if not len(bad):break
   for j in bad:
    g=np.cross(np.array([b[j]-c[j],c[j]-a[j],a[j]-b[j]]),n[j])
    v[f[j]]+=g*deficit[j]/(g*g).sum()
 return out
def run(base):
 with tempfile.TemporaryDirectory() as tmp:
  os.chdir(tmp)
  try:
   shutil.copy(root/'detailHits.json','.')
   rb.deform=adjust
   rb.evaluate(base);junctions.check(base)
   regional.regions.extend(extra)
   regional.run(base)
   groups=json.load(open('regional.json'))
   for f in ['checks7.csv','components7.csv','changes7.csv','junctions7.csv','regions7.csv','candidate.json']:
    shutil.copy(f,root/f.replace('7.csv','8.csv').replace('candidate.', 'candidate8.'))
   shutil.copy(root/'candidate.json','.')
   regional.run(base)
   for g,h in zip(groups,json.load(open('regional.json')),strict=True):
    for r,s in zip(g,h,strict=True):
     assert r[:4]==s[:4]
     r.extend([s[4],s[6]])
   json.dump(groups,open(root/'rules8.json','w'))
  finally:os.chdir(root)
if __name__=='__main__':run(list(rb.read('detail.bin')))
