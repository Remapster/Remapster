import re,json,sys,os
R='./'
D=open(R+'drawing.svg').read()
def P(i):
    m=re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,D); return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[1])]
def path(pts): return 'M'+' L'.join('%g,%g'%p for p in pts)+' Z'
def smooth(pts):
    n=len(pts); mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    s='M%g,%g'%mid(pts[-1],pts[0])
    for i in range(n): s+=' Q%g,%g %g,%g'%(pts[i]+mid(pts[i],pts[(i+1)%n]))
    return s+' Z'
w=lambda n:P('wall-%d'%n)
g={}
def add(a,s): g.setdefault(a,[]).append(s)
c19,c20=w(19),w(20)
i=c19.index((780,1471)); j=c20.index((729,1477))
river=w(24)+w(26)+w(28)+c20[1:j+1]+c19[i:][:-1]+w(29)[::1]+w(27)+w(25)
add('river','<path id="water-river" class="rm-f-water" data-layer="water" d="%s"/>'%path(river))
lag=w(36)+[(1143,978),(1138,988),(1138,997),(1149,1007),(1188,1008),(1196,1001)]
add('leremieu-lagoon','<path id="water-lagoon" class="rm-f-water" data-layer="water" d="%s"/>'%path(lag))
floor_e=[(1484,828),(1485,830),(1485,845),(1481,856),(1488,875),(1493,883),(1507,884),(1515,889),(1517,896),(1515,902)]
floor_s=[(1121,1263),(1109,1263),(1095,1259),(1078,1264),(1069,1272),(1067,1288),(1065,1291),(1055,1294)]
sea=c19[:i+1]+c20[j:]+[(380,1492),(260,1500),(120,1470),(0,1480),(0,2048),(2048,2048),(2048,600),(1960,625),(1880,640)]+w(22)[::-1]+floor_e+w(21)[::-1]+floor_s
add('coast','<path id="water-sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="%s %s"/>'%(path(sea),path(w(23))))
A=[(1548,1100),(1580,1085),(1612,1092),(1645,1085),(1655,1110),(1645,1130),(1660,1150),(1690,1155),(1712,1150),(1718,1175),(1700,1195),(1712,1215),(1750,1210),(1782,1222),(1780,1245),(1750,1252),(1715,1248),(1690,1253),(1672,1235),(1682,1200),(1665,1180),(1630,1188),(1610,1170),(1618,1140),(1600,1122),(1565,1125)]
B=[(1550,1215),(1575,1208),(1590,1225),(1585,1260),(1605,1280),(1645,1275),(1655,1295),(1640,1315),(1590,1312),(1560,1315),(1545,1295),(1553,1250)]
f=lambda q:[(round(x/2+640),round(y/2+680)) for x,y in q]
oc=lambda x,y,r:[(x-r,y-r+2),(x+2,y-r-1),(x+r+1,y-r+3),(x+r,y+r-1),(x-1,y+r+1),(x-r-1,y+r-3)]
for n,q in enumerate([f(A),f(B),oc(1359,1296,9),oc(1488,1391,9)],1):
    add('coast','<path id="pond-%d" class="rm-f-pond rm-s-water_edge" data-layer="water" d="%s"/>'%(n,smooth(q)))
S=json.load(open(R+'style/stencils.json'))
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
WL=unary_union([LineString(P(m)) for m in re.findall(r'id="((?:wall|ledge)-\d+)"',D)]+[box(918,771,935,783).exterior,Polygon(sea),Polygon(river),Polygon(lag)]
  +[Polygon(f(A)),Polygon(f(B)),box(1350,1286,1369,1306),box(1479,1381,1498,1401)]).buffer(2.5)
fl=lambda i:Polygon(P(i)).buffer(0)
m1=re.search(r'id="floor-1"[^>]*? d="([^"]+)"',D)[1].split('Z')
rings=[Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',r)]) for r in m1 if ',' in r]
FL=unary_union([rings[0].buffer(0).difference(unary_union([r.buffer(0) for r in rings[1:]])),fl('floor-3')])
SH={'conifer':[(-14,-13),(0,-52),(14,-13),(2,0),(-2,0)],'tower':[(-11,0),(-9,-29),(9,-29),(11,0)],'hill':[(-15,0),(-1,-29),(15,-3)],'mountain':[(-57,0),(-2,-71),(57,0)]}
placed=[]; TW=unary_union([LineString(P('wall-%d'%q)) for q in (16,17,18)]).buffer(4)
def st(a,name,id,x,y,k=1,mir=0,layer='decorations'):
    best=None; R0={'tower':26,'conifer':34,'hill':26,'mountain':30}[name]
    for dx in range(-R0,R0+1,2):
        for dy in range(-R0,R0+1,2):
            d=dx*dx+dy*dy
            if d>R0*R0 or (best and d>=best[0]): continue
            G=Polygon([(x+dx+u*k,y+dy+v*k) for u,v in SH[name]])
            if G.intersects(WL) or (name=='hill' and G.intersects(TW)): continue
            if (name in('conifer','tower'))!=FL.contains(G.centroid): continue
            if any(G.intersection(o).area>(0 if 'hill'!=name else .06*G.area) for o in placed): continue
            best=(d,x+dx,y+dy,G)
    if id=='lookout-3': best=(0,1063,1262,Polygon([(1063+u,1262+v) for u,v in SH[name]]))
    if id=='lookout-3': k=.9
    if not best: print('dropped',id,x,y); return
    if best[0]>200: print('moved',id,(x,y),best[1:3])
    placed.append(best[3]); st0(a,name,id,best[1],best[2],k,mir,layer)
def st0(a,name,id,x,y,k=1,mir=0,layer='decorations'):
    (W,H),(ax,ay)=S[name]['size_px'],S[name]['anchor_px']
    t=' transform="translate(%g 0) scale(-1 1)"'%(2*x) if mir else ''
    add(a,'<use id="%s" data-layer="%s" href="#rm-%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(id,layer,name,round(x-ax*k,1),round(y-ay*k,1),round(W*k,1),round(H*k,1),t))
for n,(x,y) in enumerate([(752,906),(988,1030),(1056,1256)],1): st('meadows','tower','lookout-%d'%n,x,y,layer='landmarks')
trees={'meadows':[(752,866),(790,932),(748,936),(757,985),(914,824),(944,820),(912,962),(977,966),(966,1074),(996,1070),(1167,1062),(1190,1050),(1172,1108),(1184,1144),(1234,1130),(1046,1216),(1396,1128),(1424,1150)],
 'eastern-vale':[(1436,898),(1471,898)]}
trees={'meadows':[tuple(t) for t in trees['meadows']],'eastern-vale':trees['eastern-vale']}
n=0
for a,l in trees.items():
    for x,y in l:
        n+=1; st(a,'conifer','tree-%d'%n,x,y,[.95,.9,1,.92][n%4],n%3==0)
mts=[(765,778),(880,660),(1665,1325)]
for n,(x,y) in enumerate(mts,1): st('meadows' if n<3 else 'coast','mountain','mountain-%d'%n,x,y,[1,.95,1.08][n%3],n%2==0)
hills=[(915,680),(975,662),(1000,690),(1000,716),(1034,720),(1005,744),(1040,764),(1000,780),(845,800),(780,828),(655,866),(690,846),(688,914),
(848,890),(922,872),(968,896),(1035,944),(1044,978),(1028,1000),(1064,1018),(860,966),(812,998),(893,1050),(916,1066),(930,1144),(1050,1108),(1012,1126),(1056,1156),(985,1188),(980,1216),(1090,1074),
(1115,770),(1145,756),(1206,780),(1228,798),(1290,772),(1320,790),(1250,838),(1245,870),(1394,732),(1420,782),(1448,802),(1350,834),(1366,868),
(1290,932),(1330,932),(1304,958),(1412,930),(1424,956),(1440,994),(1256,1016),(1276,1056),(1392,1054),(1340,1092),(1300,1106),(1344,1126),(1455,1036),
(1146,1160),(1168,1184),(1290,1184),(1326,1194),(1290,1208),(1172,1220),(1144,1244),
(1600,980),(1590,1012),(1520,1084),(1534,1120),(1490,1144),(1518,1164),(1306,1278),(990,1284),(1022,1294),(930,1310),(925,1372),(895,1396),(928,1406),(868,1446),(850,1470),(846,1496),
(1604,1254),(1666,1244),(1704,1266),(1630,1280),(1570,1358),(1360,1360),(1332,1376),(1390,1386),(1545,1478),(1590,1458),(1574,1504),(1448,1540)]
for n,(x,y) in enumerate(hills,1):
    a='eastern-vale' if x>1230 and y<1000 else 'coast' if y>1240 else 'meadows'
    st(a,'hill','hill-%d'%n,x,y,[1,1.08,.94,1.04,.9][n%5],n%3==1)
src=open(R+'decor.svg').read()
for a,l in g.items():
    src=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m[1]+'\n'.join(l)+'\n',src)
open(R+'out/decor.svg','w').write(src)
def lab(id,type,x,y,text,note,**k): return dict(id=id,type=type,anchor={'map':[x,y]},label=dict(text=text,align='center',valign='middle',offset=[0,0]),note=note,**k)
L=json.load(open(R+'exits.json'))['exits'][:3]
for e in L: e.pop('source',None)
def ex(e,ax,ay,ang,gap,tx,ty,align,text,note):
    e['anchor']['map']=[ax,ay]; e['arrow']=dict(angle=ang,gap=gap,length=84); e['label'].update(offset=[tx-ax,ty-ay],align=align,text=text); e['note']=note; e['label'].pop('wrap',None)
ex(L[0],648,778,180,8,538,770,'right','Misareaux\nCoast','gamemap: printed at (435, 770). exits.json: rid:z0o0>z0p1; the arrow starts where the drawn road ends')
ex(L[1],580,1124,180,10,470,1152,'right','Tavnazian\nSafehold','exits: rid:z0o2>z0q1; the game map does not name it. Two lines, to stay between two grid lines')
ex(L[2],741,1176,135,6,652,1280,'right','Tavnazian\nSafehold','exits: rid:z0o4>z0q3; the game map does not name it. South-west of the way, clear of the other exit')
W=json.load(open(R+'water-names.json'))['labels']
for l in W:
    l['label'].setdefault('offset',[0,0])
    if 'lagoon' in l['id']: l['anchor']['map'][1]=830; mv='; 6 px north, so that the grid line runs between its two lines'
    elif 'river' in l['id']: l['anchor']['map'][1]=924; mv='; 22 px north, clear of the grid line'
    else: mv=''
    l['note']='given: water-names.json; also printed on the game map (gamemap:)'+mv
L+=W+[lab('area.blueblade-fell','relief_name',1244,640,'Blueblade\nFell','gamemap: printed at (1244, 640)')]
json.dump({'units':'px','labels':L},open(R+'out/labels.json','w'),indent=1)
