"""Build V13 from the dated atlas assets, never promoting a mesh test to expert review."""
from audit import read
from rebuild import labels
import csv,json,re,hashlib,sqlite3,collections,numpy as np
from pathlib import Path
def load(f):return json.loads(Path(f+'.json').read_text())
def rows(f):return list(csv.reader(open(f+'.csv',encoding='utf-8-sig')))[1:]
regions='顱骨與顱底 顳顎與顏面 枕下與上頸椎 中下頸椎 頸前與頸外側 胸廓出口 肩胛胸廓 肩關節與腋窩 上臂 手肘 前臂 手腕與手掌 手指 胸椎與肋骨 胸腔與橫膈 腹部與腹壁 腰椎與腰神經叢 薦骨與骨盆底 髖關節與臀部 大腿 膝關節 小腿 踝關節 足底與腳趾'.split()
systems='骨骼 關節韌帶 肌肉肌腱 神經 心血管 淋巴 內臟 體表 筋膜'.split()
marks='顱底孔道與顱腔 顳顎關節與下顎骨 枕骨與寰樞椎 頸椎與椎間孔 頸動脈鞘與頸筋膜 第一肋骨與斜角肌間隙 肩胛骨與胸壁 肱骨頭與腋窩 肱骨與肌間隔 肘窩與肱骨髁 橈尺骨與骨間膜 腕骨與支持帶 指骨與腱鞘 胸椎與肋間隙 胸膜與縱膈 腹壁與腹膜 腰椎與腰大肌 薦骨與骨盆底 髖臼與深臀間隙 股骨與大腿筋膜 膝關節與膕窩 脛腓骨與小腿筋膜 內外踝與支持帶 足弓與足底筋膜'.split()
tasks=['核對骨面、關節對位、附著標誌及孔道','辨認兩端附著、跨越關節及鄰近通道','查起止點、走向及深淺層，區分肌腱與滑囊','核對中樞定位或周邊神經的來源、分支與穿行','查上游與下游、分叉及伴行組織','核對分群、引流方向及伴行血管','核對包覆層、相鄰器官及出入口','核對體表投影與深層標誌','查附著、相鄰分層與穿越結構']
rules=[
(4,'disc C|pulposus C'),
(17,'disc L|pulposus L'),
(14,'disc T|pulposus T'),
(2,'maxilla|labii|orbicularis|digastric muscle'),
(5,'jugulo|pharynx'),
(11,'flexor digitorum (superficialis|profundus)|flexor pollicis longus|extensor pollicis longus'),
(13,'digit of hand'),
(23,'calcaneal tendon|tarsal tunnel'),

(24,'of foot|of toe|halluc|plantar|metatars|digiti minimi of foot|pedis|calcaneonavicular|cuneiform|cuboid|navicular bone'),
(23,'ankle|talofibular|calcaneofibular|talus|calcaneus|malleol|tarsal tunnel|achilles|calcaneal tendon'),
(13,'of hand.*finger|phalanx.*hand|finger|thumb|pollicis|digital.*(median|ulnar|hand)|interphalangeal.*hand'),
(12,'wrist|carpal|hand|scaphoid|pisiform|palmar|hamate|trapezium|trapezoid bone|capitate|lunate bone|thenar|palmaris brevis'),
(10,'elbow|cubital|anconeus|olecranon|annular ligament of radius'),
(11,'forearm|antebrach|pronator|supinator|^ulna[.]|^radius[.]|flexor carpi|extensor carpi|median nerve|ulnar nerve|radial artery|ulnar artery'),
(8,'(?<!m)axilla|rotator cuff|glenoid|glenohumeral|acromio|deltoid|teres (major|minor)|supraspinatus|infraspinatus|subscapular|pectoral nerve|pectoralis minor|cord of brachial|shoulder'),
(9,'humerus|brachii|brachialis|brachial (artery|vein|fascia)|musculocutaneous|^radial nerve'),
(7,'scapul|rhomboid|thoracodorsal|serratus anterior|trapezius|long thoracic nerve'),
(6,'clavicl|brachial plexus|subclavi|scalenus|first rib'),
(3,'suboccipital|occipital nerve|capitis posterior|obliquus capitis|atlas |^axis |rectus.*capitis (major|minor|posterior)|obliquus .*capitis|vertebra c[12]$|atlanto'),
(4,'vertebra c|cervical vertebra|longus colli|longus capitis|vertebral artery'),
(5,'neck|cervical|jugular|carotid|thyroid|hyoid|laryn|sternocleidomastoid|platysma|trachea|glossopharyngeal|stylopharyngeus'),
(2,'mandib|masseter|pterygoid|temporomandib|facial |maxilla|parotid|trigeminal|tongue|lingual|temporalis|bucc|lip[.]|zygomatic|teeth'),
(1,'brain|cerebr|cerebell|cranial|sulcus|gyrus|gyri|dural|optic|ophthalmic|skull|sphenoid|occipital bone|temporal bone'),
(14,'rib|intercostal|vertebra t|costovertebral|sternum|costal cartilage'),
(15,'heart|pleura|lung|pulmon|bronch|diaphragm|coronary|aortic arch|mediastin|atrium|thoracic aorta'),
(17,'vertebra l|lumbar|psoas|thoracolumbar|lumbar plexus'),
(18,'sacral|sacrum|pelvi|perine|pudend|levator ani|coccy|obturator internus|bladder|rectum|prostate|anal |testis|penis'),
(16,'abdomin|(?<!di)gastric|mesenter|kidney|renal|liver|hepat|spleen|splenic|intestin|pancre|colon|stomach|duoden|peritone'),
(19,'sciatic|piriform|glute|hip |acetabul|gemellus|quadratus femoris|obturator externus'),
(21,'knee|popliteal|menisc|patell|cruciate|genicular'),
(20,'thigh|femoral|femur|adductor (magnus|brevis|longus)|quadriceps|sartorius|gracilis|semitend|semimembr|fascia lata'),
(22,'leg[.]|crural|sural|gastrocnemius|soleus|tibial|fibular|^tibia[.]|^fibula[.]')]
def zone(x,y,z):
 x=abs(x)
 if y>=162:return 2 if z>3 and y<170 else 1
 if y>=151:return 3 if y>=158 and z<0 else 4 if z<-2 and x<5 else 5
 if x>16 and y>69:
  return 8 if y>137 else 9 if y>119 else 10 if y>109 else 11 if y>92 else 12 if y>81 else 13
 if y>123:return 7 if x>8 and z<-4 else 14 if z<-5 else 15
 if y>102:return 17 if z<-2 else 16
 if y>82:return 19 if x>6 else 18
 return 20 if y>53 else 21 if y>41 else 22 if y>11 else 23 if y>6 else 24
def classify(n,v):
 p=v.mean(0);r=next((i for i,rx in rules if re.search(rx,n,re.I)),0)
 if (p[1]>159 and r in (8,9,10,11,12,13,16,18,19,20,21,22,23,24)) or (p[1]<65 and r in range(1,19)):r=0
 if 'foot' in n.lower() or p[1]<12 and r in (12,13,11):r=24
 if p[1]>70 and r==24:r=0
 if n=='Human skin':return list(range(1,25)),'全身'
 ext={'Median nerve':[9,10,11,12],'Ulnar nerve':[9,10,11,12],'Radial nerve':[9,10,11],'Sciatic nerve':[20,21],'Tibial nerve':[21,23],'Common fibular nerve':[21],'Roots of brachial plexus':[4,5],'Vertebral artery':[3,1],'Glossopharyngeal nerve (IX)':[1,2],'Femoral nerve':[17,18],'Brachial artery':[10],'Subclavian artery':[5],'First rib':[14]}
 more=ext.get(re.sub(r'\.[lr]$|^(Right|Left) ','',n),[])
 freq=collections.Counter(zone(*x) for x in v[::max(1,len(v)//250)])
 if not r:more.extend(i for i,t in freq.items() if t>=.25*freq.total())
 return list(dict.fromkeys([r or freq.most_common(1)[0][0],*more])),'名稱' if r else '座標推估'
print('decoding',flush=True)
base=list(read('detail.bin'))
parts=load('parts122')
fascia=load('fascia')
names=[x[0] for x in base]
def side(n):return '左' if re.search(r'\.l$|^Left ',n) else '右' if re.search(r'\.r$|^Right ',n) else ''
variants={}
for sd in '右左':
 for key,(v,f) in parts.items():
  if key.startswith(sd+'1'):
   k=key[2:];variants[sd+k]=len(base)
   base.append((sd+k,3,np.reshape(v,(-1,3)),np.reshape(f,(-1,3))))
objects=[];digest={};pairs={};issues=[];events=[]
def issue(i,t,msg):issues.append([i,t,msg])
def event(v,i,j,msg,src):events.append([v,i,j,msg,src])
def pair(i,j,rel,src):pairs[i,j,rel]=src
for i,(n,k,v,f) in enumerate(base):
 sd=side(n);key=re.sub(r'\.[lr]$|^(Left|Right) ','',n)
 if i>=len(names):
  sd=n[0];key=n[1:];rr=[{'舌咽神經':5,'頸動脈竇支':5,'下幹後股':6,'腓腸神經':22,'正中神經遠段':11,'尺神經':11}.get(key,8)];method='試版'
  issue(i,'推估重建','V12.2 局部替換或分段，保留 V12 對照')
 else:
  if i>=len(names)-len(fascia):k=8
  rr,method=classify(n,v)
 count=len(np.unique(labels(v,f)[f.ravel()]))
 if count>1:issue(i,'斷裂待判',f'{count} 個網格連通片，可能是正常分群')
 h=hashlib.sha256(np.unique(v.astype('f'),axis=0).tobytes()).hexdigest()
 if h in digest:
  for a,b in [(i,digest[h]),(digest[h],i)]:issue(a,'疑似重複',f'頂點集合與 #{b} 一致')
 digest[h]=i
 objects.append(dict(id=i,name=n,side=sd,sys=k,regions=rr,method=method,verts=len(v),faces=len(f),pieces=count,status=2))
 if i<len(names):
  opp=n[:-1]+('r' if sd=='左' else 'l') if n.endswith(('.l','.r')) else re.sub('^(Right|Left) ',('Right ' if sd=='左' else 'Left '),n)
  if sd and opp in names:pair(i,names.index(opp),'對側同名結構，核對側別與相對骨標，允許不對稱','名稱配對')
print(len(objects),flush=True)
def locate(n):return names.index(n) if n in names else None
def mirror(i):
 n=names[i]
 return locate(n[:-1]+'r' if n.endswith('.l') else re.sub('^Left ','Right ',n))
# Each entry gives a regional comparison frame, not an inferred attachment.
frames=[[156,1339],[164,158,790],[251,252,151],[255,256,1401],[740,742,2140,1376],[216,130,1401,1968,2413],[132,1408,1226],[90,132,1230,2240,1413],[90,1476,2237],[128,115,1463],[115,128,1148,1160,1476],[117,88,1325,1476,1142,1144,1154],[98,1467],[273,222,1481],[1272,2751,2008],[2771,2769,1272],[262,1014,1502,1507],[264,68,1574],[68,1006,1537,60],[60,994,1502,2307,2481],[64,2298,2476,1538,1543],[66,62,1529,2266],[58,46,1299,1538,2289],[8,46,1541]]
prompts=['視神經通過蝶骨視神經管','下顎髁與顳骨構成顳顎關節，核對翼外肌附著','核對枕骨、寰椎及樞椎上下排列','核對神經根與相應椎間孔，臂叢根為合併物件','核對迷走神經在頸動脈鞘內的位置','臂叢及鎖骨下動脈在前中斜角肌間，靜脈在前斜角肌前方','肩胛上神經沿切跡至岡上、岡下窩','棘上肌腱走向大結節，後束位於腋動脈第二段後方','正中神經與肱動脈伴行並改變相對位置','尺神經經肱骨內上髁後方及肘隧道','正中神經通常通過旋前圓肌兩頭間','正中神經與屈肌腱走在屈肌支持帶深面','指神經伴行於手指兩側，核對掌側與背側','肋間神經沿肋溝走行','食道穿膈肌食道裂孔，主動脈經主動脈裂孔','核對肝胃與膈肌下方相對位置','股神經從腰大肌外側出，閉孔神經從內側出','核對陰部神經繞坐骨棘及進入陰部管','坐骨神經通常經梨狀肌下方，保留變異','股三角常見排列由外至內為神經、動脈、靜脈','膕窩中央由淺至深為脛神經、膕靜脈與膕動脈','深腓神經與脛前動脈在前腔室伴行','脛神經與脛後血管經屈肌支持帶深面','核對足底神經分支與肌層及足弓']
assert len(frames)==len(prompts)==len(regions)==24
for r,ids in enumerate(frames,1):
 for i in ids:
  for j in {i,mirror(i)}-{None}:
   if r not in objects[j]['regions']:objects[j]['regions'].append(r)
def frame(o,r):
 return [j for i in frames[r-1] if (j:=(mirror(i) if o['side']=='右' else i))!=None and j!=o['id']]
for o in objects:
 i=o['id'];r=o['regions'][0]
 for j in frame(o,r)[:2]:pair(i,j,'區域定位參照，核對相對方向與深淺，不預設接觸','分區工作表')
 o['task']=tasks[o['sys']]+' · '+marks[r-1]
def track(v,i,j,msg,f):
 event(v,int(i),int(j),msg,f+'.csv')
for v in ['7','8']:
 for a,b,_,_,m in rows('changes'+v):track(v,a,b,m+'相交','changes'+v)
 for r in rows('regions'+v):track(v,r[2],r[3],r[0]+' 間距 '+r[7]+' mm','regions'+v)
for r in rows('follow8'):
 track('8',r[0],r[1],'追查 V7 · '+r[7],'follow8')
for r in rows('changes11'):track(r[0],r[1],r[2],'調整後間距 '+r[-1]+' mm','changes11')
for f,v in [('channels11',11),('channels12',12)]:
 for r in rows(f):
  i,j=map(int,r[4:6] if v==11 else r[2:4])
  if v==11:pair(i,j,r[1]+' · '+r[2]+'待核對','channels11.csv')
  track(r[0] if v==11 else '12',i,j,(r[1]+' · '+r[2] if v==11 else r[0])+' 間距 '+r[9 if v==11 else 5]+' mm',f)
for r in rows('changes12'):track('12',*r[:2],r[-1]+' · 相交 '+r[4]+' → '+r[5],'changes12')
for r in rows('seams12'):track('12',r[2],r[3],r[0]+' · '+r[7]+' 邊閉環','seams12')
for r in rows('review121'):track('12.1',r[4],r[5],r[-1],'review121')
for r in rows('links121'):
 track('12.1',r[3],r[4],r[-1]+' · '+r[6]+' mm','links121')
 if '待查' in r[-1]:
  for i in r[3:5]:issue(int(i),'疑似錯位','V12 鄰近相交，V12.2 另有局部試調')
mapping={}
sides='右左'
for sd in sides:
 for k,i in zip('舌咽神經 內頸動脈 外頸動脈 頸總動脈 內頸靜脈 莖突咽肌 上幹 中幹 下幹 上幹前股 中幹前股 下幹前股 上幹後股 中幹後股 下幹後股 後束 腋動脈 腋靜脈 胸小肌 胸外側神經 正中神經 尺神經 腋神經 坐骨神經 脛神經 腓總神經 腓腸內側皮神經 腓腸交通支 腓腸神經'.split(),[1374,2140,2074,1967,2359,736,1387,1393,1397,1389,1394,1398,1388,1395,1399,1413,2240,2412,1289,1415,1476,1463,1412,1537,1538,1543,1497,1496,1495]):
  j=i if sd=='左' else mirror(i);assert j!=None
  mapping[sd+k]=j;objects[j]['alias']=k
  assert np.array_equal(np.reshape(parts[sd+'0'+k][1],(-1,3)),base[j][3]) or str(j) in load('candidate12')['meshes'] or str(j) in load('candidate8')['meshes'],(k,j)
 for k in variants:
  if k.startswith(sd):
   p=mapping.get(k,mapping[sd+'正中神經'] if k[1:].startswith('正中神經') else mapping[sd+'尺神經'] if k[1:]=='內側束' else None)
   if p!=None:
    objects[variants[k]]['parent']=p
    event('12.2',p,variants[k],'另有局部試版，勿視為獨立原件','V122.md')
def vid(sd,k):return variants.get(sd+k,mapping.get(sd+k))
for sd,a,b,kind,before,after,num in rows('checks122'):
 i,j=vid(sd,a),vid(sd,b)
 assert i!=None and (j!=None or kind=='量測'),(a,b)
 event('12.2',i,j,kind+' · '+b+' '+after+' mm · '+num+' 共邊','checks122.csv')
 if j!=None:pair(i,j,'試版 · '+kind,'checks122.csv')
for sd,y,k,x,z in rows('planes122'):track('12.2',vid(sd,k),vid(sd,'腋動脈'),f'Y {y} 向外 {x} · 向前 {z} mm','planes122')
for v,f in [('7','candidate'),('8','candidate8'),('11','candidate11'),('12','candidate12')]:
 for i in load(f)['meshes']:
  event(v,int(i),None,'網格修訂',f+'.json')
  if v!='7':
   objects[int(i)]['status']=1
   issue(int(i),'推估重建','V'+v+' 曾調整網格，未經專業複核')
for i in variants.values():objects[i]['status']=1
for i,t,m in issues:
 if t=='疑似錯位':objects[i]['status']=3
for n,k,r in [('膈神經',3,5),('枕大神經',3,3),('枕小神經',3,3),('頸動脈鞘',8,5),('陰部神經管',8,18),('Frohse 弓',8,11),('胸骨肌與胸骨筋膜',2,15),('腹直肌鞘外側',8,16),('縱膈與心包膜',8,15)]:
 i=len(objects);objects.append(dict(id=i,name=n,sys=k,regions=[r],method='查缺',side='',status=5,task='查核獨立模型、同義詞與合併物件'))
 issue(i,'缺失待核','尚未對應獨立網格，不能排除包含於合併物件')
# spatial candidates filtered by side, kept separate from normative relationships
hits={tuple(r[:2]) for r in load('detailHits')}
for p in ['candidate8','candidate11','candidate12']:
 q=load(p);changed=set(map(int,q['meshes']))
 hits={e for e in hits if not changed.intersection(e)}|{tuple(r[:2]) for r in q['hits']}
adj=collections.defaultdict(list)
for a,b in sorted(hits):
 adj[a].append(b);adj[b].append(a)
for o in objects:
 i=o['id']
 if i>=len(names):continue
 o['near']=sorted(adj[i],key=lambda j:(objects[j]['sys']==7,not set(o['regions']).intersection(objects[j]['regions']),objects[j]['sys']==o['sys'],j))
 if o['sys']==3 and re.match(r'^(Median|Ulnar|Radial|Sciatic|Tibial|Femoral|Common fibular|Axillary|Musculocutaneous) nerve\.',o['name']):
  for j in o['near']:
   if objects[j]['sys']==0:issue(i,'疑似錯位',f'V12 與骨 #{j} 相交，查溝槽及截面');o['status']=3
for o in objects:
 if o['id']>=len(names):continue
 for j in o['near']:
  if o["id"]==j:continue
  if objects[j]['sys']==7:continue
  pair(o['id'],j,'表面相交，查正常接觸或穿插','V12 觀測')
  break
# Expected relationships inferred from explicit names, never from proximity.
indices=collections.defaultdict(list)
for i,n in enumerate(names):indices[n.casefold()].append(i)
for i,n in enumerate(names):
 for j in indices[n.casefold()]:
  if j!=i:issue(i,'疑似重複',f'同名物件 #{j}，需核對分段')
 m=re.search(r'(?i)\b(?:branch(?:es)?|division|tributary|head|tendon|sheath) of (.+)',n)
 if m:
  for j in indices.get(m[1].casefold(),[]):
   if i!=j:pair(i,j,'核對所屬結構、分支或附著位置，確認側別與連續性','名稱推定 · 待複核')
 m=re.fullmatch(r'Intervertebral disc ([CTL]\d+)-([CTLS]\d+)',n)
 if m:
  for level,end in zip(m.groups(),['下','上']):
   target={'C2':'Axis (C2)','S1':'Sacrum'}.get(level,'Vertebra '+level)
   if target in names:pair(i,names.index(target),'椎間盤鄰接 '+level+' 椎體'+end+'終板','典型解剖 · 待複核')
print('regions',collections.Counter(o['regions'][0] for o in objects))
print('issues',collections.Counter(q[1] for q in issues),len(pairs),len(events))
for a,b,txt in [
 (1339,156,'視神經經蝶骨視神經管'),(164,158,'髁突與顳骨關節面隔關節盤相對'),(251,151,'寰椎上關節面對枕髁'),(255,256,'C5 在 C6 上方'),(740,742,'前斜角肌在中斜角肌前方'),(1401,740,'臂叢根通常在前斜角肌後方'),(1401,742,'臂叢根通常在中斜角肌前方'),(1968,740,'鎖骨下動脈經前斜角肌後方'),(2413,740,'鎖骨下靜脈經前斜角肌前方'),(1408,132,'肩胛上神經經肩胛上切跡'),(1230,90,'棘上肌腱止於大結節上面'),(1413,2240,'後束在腋動脈第二段後方'),(1476,2237,'正中神經自肱動脈外側轉向內側'),(1463,90,'尺神經經肱骨內上髁後方'),(1476,1148,'正中神經通常經旋前圓肌兩頭間'),(1476,1325,'正中神經經腕部屈肌支持帶深面'),(1467,98,'指神經在指骨側方走行'),(1481,222,'相應肋間神經沿肋溝走行'),(2751,1272,'食道經橫膈食道裂孔'),(2771,1272,'肝的膈面位於橫膈下方'),(1502,1014,'股神經從腰大肌外側緣出'),(1507,1014,'閉孔神經從腰大肌內側緣出'),(1574,68,'陰部神經繞坐骨棘附近'),(1537,1006,'坐骨神經通常從梨狀肌下方出'),(1502,2307,'股三角近端股神經位於股動脈外側'),(1538,2476,'膕窩中段脛神經較膕靜脈淺'),(1529,2266,'深腓神經與脛前動脈同走前腔室'),(1538,1299,'脛神經經踝部屈肌支持帶深面'),(1541,1538,'足底外側神經通常源自脛神經')]:
 for x,y in {(a,b),(mirror(a),mirror(b))}:
  if None not in (x,y):pair(x,y,txt,'典型解剖 · 待複核')
# Recover per-mesh evidence without inferring anatomic validity.
for v in ['7','8','11','12']:
 for r in rows('junctions'+v):
  if r[2] in names and r[3] in names:event(v,locate(r[2]),locate(r[3]),r[1]+' 端區接觸 '+r[-1],'junctions'+v+'.csv')
for i,n,j,m,*counts in rows('bone8'):
 if counts[-1]=='1':event('8',int(i),int(j),'骨面相交樣本，需分辨孔道及骨面','bone8.csv')
for sd,k,added,lost in rows('adjacent122'):
 event('12.2',vid(sd,k),None,'相交新增 '+(added or '無')+'／移除 '+(lost or '無'),'adjacent122.csv')
for i,a in enumerate(objects):
 assert a['id']==i and a['regions'] and all(1<=r<=24 for r in a['regions'])
 assert any(x==i for x,y,z in pairs) or a['status']==5

assert len(rows('review121'))==22 and len(rows('checks122'))==98
assert len(rows('follow8'))==44
assert len(objects)==2933 and all(o['status'] not in [0,4] for o in objects)
info=dict(version='13.0',regions=regions,marks=marks,systems=systems,prompts=prompts,objects=objects,frames=[[[mirror(i) for i in ids],ids] for ids in frames],issues=issues,relations=[[*p,z] for p,z in pairs.items()],events=events,variants=variants,base=len(names))
Path('registry.json').write_text(json.dumps(info,ensure_ascii=False,separators=(',',':')))
Path('patch13.json').write_text(json.dumps({i:parts[k[0]+'1'+k[1:]] for k,i in variants.items()},separators=(',',':')))
out=Path('../V13');out.mkdir(exist_ok=True)
def save(f,h,rr):
 with (out/(f+'.csv')).open('w',encoding='utf-8-sig',newline='') as file:csv.writer(file).writerows([h.split(),*rr])
status='專業複核 幾何校正 尚待確認 疑似錯位 確認錯誤 缺失待核'.split()
save('inventory','ID 名稱 類別 主要區域 所屬區域 分區依據 狀態 連通片 頂點 三角面 核對任務',[[o['id'],o['name'],systems[o['sys']],regions[o['regions'][0]-1],'、'.join(regions[x-1] for x in o['regions']),o['method'],status[o['status']],o.get('pieces'),o.get('verts'),o.get('faces'),o['task']] for o in objects])
save('flags','ID 名稱 類別 原因',[[i,objects[i]['name'],t,m] for i,t,m in issues])
save('relations','甲ID 乙ID 甲 乙 任務 來源',[[i,j,objects[i]['name'],objects[j]['name'],m,s] for i,j,m,s in info['relations']])
save('timeline','版本 ID 關聯ID 摘要 來源',events)
db=sqlite3.connect(out/'atlas.sqlite')
db.executescript('''
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS reviews(name TEXT, revision TEXT, relation TEXT, status INTEGER CHECK(status BETWEEN 0 AND 5), evidence TEXT NOT NULL, reviewer TEXT NOT NULL, reviewed_at TEXT);
DROP TABLE IF EXISTS membership;DROP TABLE IF EXISTS relationships;DROP TABLE IF EXISTS events;DROP TABLE IF EXISTS flags;DROP TABLE IF EXISTS raw;DROP TABLE IF EXISTS objects;DROP TABLE IF EXISTS regions;
CREATE TABLE regions(id INTEGER PRIMARY KEY,name,landmarks,prompt);
CREATE TABLE objects(id INTEGER PRIMARY KEY,name,system,side,method,status,pieces,task,base_id);
CREATE TABLE membership(object_id REFERENCES objects,region_id REFERENCES regions,priority);
CREATE TABLE relationships(a REFERENCES objects,b REFERENCES objects,task,source);
CREATE TABLE events(version,a REFERENCES objects,b REFERENCES objects,description,source);
CREATE TABLE flags(object_id REFERENCES objects,category,detail);
CREATE TABLE raw(source,row_num,record_json);
CREATE INDEX by_source ON events(a);CREATE INDEX by_target ON events(b);CREATE INDEX by_object ON relationships(a);
''')
for i,r in enumerate(regions):db.execute('insert into regions values(?,?,?,?)',(i+1,r,marks[i],prompts[i]))
for o in objects:db.execute('insert into objects values(?,?,?,?,?,?,?,?,?)',(o['id'],o['name'],systems[o['sys']],o['side'],o['method'],status[o['status']],o.get('pieces'),o['task'],o.get('parent')))
db.executemany('insert into membership values(?,?,?)',[(o['id'],r,j) for o in objects for j,r in enumerate(o['regions'])])
for table,rr in [('relationships',info['relations']),('events',events),('flags',issues)]:
 db.executemany('insert into '+table+' values('+','.join('?'*len(rr[0]))+')',rr)
for f in sorted(Path('.').glob('*.csv')):
 db.executemany('insert into raw values(?,?,?)',[(f.name,i+1,json.dumps(r,ensure_ascii=False)) for i,r in enumerate(csv.reader(open(f,encoding='utf-8-sig')))])
db.commit()
print('db',len(events),db.execute('select count(*) from raw').fetchone(),db.execute('pragma integrity_check').fetchone())
