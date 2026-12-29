from merge148 import *
def group(b,i,row):
 name=M[i][0].lower()
 if not re.search('nerv|arter|vein|branch|plexus|gangli|root|trunk|cord|ramus|aorta|sinus|vena|venous|arch|cauda equina|chorda tympani',name):return '其他組織'
 cat=classify(b,i)
 if cat.startswith('非一般'):return cat
 if cat.startswith('骨內'):return cat
 if not row[0]:return '骨面邊界待核'
 if not row[2]:return '僅表面或取樣不足'
 if cat.startswith('含孔'):return cat
 if row[3]>=4 and row[4]>=.1 and re.search('nerv|artery|vein|arch|aorta',name) and not re.search('digital|branches|branch of',name):return '優先核對骨內連片'
 return '其餘骨內訊號'
if __name__=='__main__':
 src=list(csv.reader(open('scan148.csv',encoding='utf-8-sig')))[1:];d=refine();rows=[]
 for r in src:
  b,i=int(r[0]),int(r[2]);before=[int(n) for n in r[7:11]]+[float(r[11])]+r[12:]
  after=scan(b,i,d[i]) if i in d else before
  coll=int(hit(O(b),obj(*d[i]))) if i in d else int(r[6])
  a=group(b,i,before);z=group(b,i,after) if coll or after[2] else '整合後未再檢出'
  rows.append([a,z,*r[:5],r[6],coll,*before[:5],*after,*before[5:]])
 print(Counter(r[0] for r in rows));print(Counter(r[1] for r in rows))
 with open('triage148.csv','w',encoding='utf-8-sig',newline='') as out:
  csv.writer(out).writerows([['初篩分類','整合後','骨ID','骨名','對象ID','名稱','類型','舊面相交','新面相交','舊雙面邊','舊盒內點','舊陽性','舊最大連片','舊軸向指標','新雙面邊','新盒內點','新陽性','新最大連片','新軸向指標','新X','新Y','新Z','舊X','舊Y','舊Z'],*sorted(rows)])
