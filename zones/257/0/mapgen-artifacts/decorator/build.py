import re
P='out/decor.svg'
s=open(P).read()
G={}
def add(a,id,layer,cls,geo,extra=''):
    tag='circle' if isinstance(geo,tuple) else 'path'
    g=('cx="%s" cy="%s" r="%s"'%geo) if tag=='circle' else 'd="%s"'%geo
    G.setdefault(a,[]).append(f'<{tag} id="{id}" data-layer="{layer}" class="{cls}" {g}{extra}/>')
def rect(x0,y0,x1,y1): return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'
PB='rm-f-paper rm-s-building'; GB='rm-f-building rm-s-building'; PD='rm-f-paper rm-s-decoration'
# --- water
coastN=[(1250,237),(1195,245),(1160,258),(1115,272),(1100,300),(1064,328)]
upper=[(1042,348),(1032,392),(1012,428),(991,448),(978,478),(938,492),(914,520),(917,565),(928,605)]
town=[(928,617),(826,617),(710,732),(710,1372),(826,1487),(864,1487),(864,1498),(944,1498),(944,1562)]
low=[(942,1597),(950,1630),(963,1660),(975,1690),(978,1725),(984,1757),(993,1784)]
coastS=[(993,1784),(1024,1822),(1035,1855),(1042,1884),(1085,1916),(1100,1950),(1118,1963),(1150,1972)]
L=lambda ps:'M'+' L'.join('%d,%d'%p for p in ps)
add('coast','water.sea','water','rm-f-water',L([(0,0),(1290,0)]+coastN+upper+town+low+coastS[1:]+[(1185,2048),(0,2048)])+' Z')
add('coast','coast.north','decorations','rm-s-decoration',L(coastN),' data-unreached="1"')
add('coast','coast.south','decorations','rm-s-decoration',L(coastS),' data-unreached="1"')
def basin(a,i,x0,x1,y0,y1,edge):
    add(a,f'water.basin.{i}','water','rm-f-pond',rect(x0,y0,x1,y1))
    add(a,f'basin-edge.{i}','water','rm-s-water_edge',f'M{x0},{edge} L{x1},{edge}')
for a,i,x0,x1,y0,y1,e in [
 ('lower-town',1,877,909,989,1001,989),('lower-town',2,922,978,989,1001,989),
 ('lower-town',3,877,909,1103,1115,1115),('lower-town',4,922,953,1103,1115,1115),
 ('ramp',5,1160,1190,874,886,874),('ramp',6,1203,1234,874,886,874),
 ('esplanade',7,1248,1280,1142,1154,1142),('esplanade',8,1292,1324,1142,1154,1142),
 ('esplanade',9,1350,1382,1142,1154,1142),('esplanade',10,1395,1426,1142,1154,1142),
 ('esplanade',11,1236,1280,1231,1243,1243),('esplanade',12,1292,1324,1231,1243,1243),
 ('esplanade',13,1350,1382,1231,1243,1243),('esplanade',14,1395,1426,1231,1243,1243)]:
    if i in(5,6):  # the wall itself is the edge at the back
        add(a,f'water.basin.{i}','water','rm-f-pond',rect(x0,873,x1,y1)); add(a,f'basin-edge.{i}','water','rm-s-water_edge',f'M{x0},873 L{x1},873'); continue
    basin(a,i,x0,x1,y0,y1,e)
add('lower-town','water.pool','water','rm-f-water rm-s-water_edge',rect(1037,1034,1068,1071))
# --- gold
add('lower-town','peacekeepers','landmarks',GB,rect(741,904,847,978)+' M766,961 L847,961 M838,904 L838,961')
add('lower-town','scouts','landmarks',GB,rect(741,1122,847,1196)+' M766,1178 L847,1178 M838,1122 L838,1178')
add('lower-town','library','landmarks',GB,(784,1293,59))
add('lower-town','auction-house','landmarks',GB,rect(1030,1270,1074,1372))
add('lower-town','mog-house','landmarks',GB,rect(915,1373,966,1498))
add('ramp','item-shop','landmarks',GB,rect(1248,873,1273,925))
add('ferry-hall','ferry-building','landmarks',GB,rect(901,632,979,694))
# --- lawns, fountain
add('lower-town','lawn.peacekeepers','decorations','rm-s-decoration',rect(745,982,843,1007))
add('lower-town','lawn.scouts','decorations','rm-s-decoration',rect(745,1095,843,1118))
add('lower-town','lawn.square','landmarks','rm-s-decoration','M884,1026 L978,1026 L978,1078 L884,1078 L872,1066 L872,1038 Z')
add('lower-town','fountain-planter','landmarks',PD,'M947,1037 L957,1037 L965,1030 L968,1030 L977,1037 L977,1068 L968,1074 L965,1074 L957,1068 L947,1068 L939,1058 L939,1047 Z')
add('esplanade','garden.octagon-middle','decorations',PD,(1338,1365,3))
add('lower-town','fountain','landmarks',PB,(962,1052,11))
add('lower-town','fountain-inner','landmarks','rm-s-building',(962,1052,4))
add('esplanade','garden.octagon','decorations','rm-s-decoration','M1330,1347 L1346,1347 L1357,1358 L1357,1373 L1346,1384 L1330,1384 L1319,1373 L1319,1358 Z')
add('esplanade','garden.shop','decorations',PD,rect(1251,934,1276,964))
# --- bridge towers
add('big-bridge','bridge-tower.north','landmarks',PB,rect(599,981,616,998))
add('big-bridge','bridge-tower.south','landmarks',PB,rect(599,1106,616,1123))
# --- aqueduct towers
bay='M1146,1037 L1123,1037 L1113,1043 L1109,1052 L1113,1061 L1123,1067 L1146,1067'
add('aqueduct-west','tower-square-fill','landmarks','rm-f-paper','M1146,1037 L1123,1037 L1113,1043 L1109,1052 L1113,1061 L1123,1067 L1146,1067 L1146,1087 L1069,1087 L1069,1017 L1146,1017 Z')
add('aqueduct-west','tower-square','landmarks','rm-s-building','M1146,1067 L1146,1087 L1069,1087 L1069,1017 L1146,1017 L1146,1037')
add('aqueduct-west','tower-square-mouth','landmarks','rm-s-trail','M1146,1037 L1146,1067')
add('aqueduct-west','tower-square-dome','landmarks','rm-s-building',(1108,1052,31))
add('aqueduct-west','tower-turned','landmarks',PB,'M1141,1484 L1175,1543 L1108,1581 L1074,1521 Z')
add('aqueduct-west','tower-turned-dome','landmarks','rm-s-building',(1124,1532,29))
add('aqueduct-west','tower-south','landmarks',PB,rect(1231,1557,1304,1634))
add('aqueduct-west','tower-south-dome','landmarks','rm-s-building',(1267,1596,30))
add('aqueduct-west','tower-north-dome','landmarks',PB,(1171,525,30))
add('aqueduct-east','tower-east','landmarks',PB,rect(1446,648,1524,722))
add('aqueduct-east','tower-east-dome','landmarks','rm-s-building',(1485,686,30))
add('aqueduct-east','tower-north-east-dome','landmarks',PB,(1548,544,29))
# --- stairs
add('ramp','stairs.bay','stairs','rm-s-stair',' '.join(f'M1149,{y} L1158,{y}' for y in(1068,1072,1076,1080,1084)))
add('ramp','stairs.side','stairs','rm-s-stair',' '.join(f'M1235,{y} L1246,{y}' for y in(942,946,950,954,958)))
add('lower-town','stairs.library','stairs','rm-s-stair',' '.join(f'M{836-d},{1231+d} L{845-d},{1240+d}' for d in(0,3,6,9)))
add('lower-town','stairs.library-sides','decorations','rm-s-decoration','M836,1230 L824,1242 M846,1240 L833,1253')
# --- house lines the game map draws
H={'lower-town':[('nw','M735,707 L735,783 M710,773 L735,773 M741,701 L859,701 M829,701 L829,745 M859,694 L901,694 M859,694 L859,725 L928,725'),
 ('ne','M979,694 L995,694 L995,733 M954,733 L1074,733 M1042,822 L1074,822'),
 ('mid','M798,791 L798,886'),
 ('cafe','M877,937 L952,937 L952,973 M877,973 L909,973 M922,973 L952,973 M952,964 L992,964 M992,964 L992,988'),
 ('pier','M1043,1001 L1043,1026 M1043,1001 L1074,1001 M1030,1026 L1069,1026'),
 ('sw','M877,1219 L953,1219 M953,1206 L953,1270 M1031,1206 L1031,1270')],
 'esplanade':[('north','M1285,895 L1326,895 L1326,925 L1350,925 L1350,895 L1391,895 L1391,960 M1362,960 L1440,960 L1440,1117 M1276,960 L1313,960'),
 ('mid','M1248,1052 L1316,1052 M1276,1052 L1276,1025 L1316,1025 M1350,1052 L1440,1052'),
 ('gardens','M1248,1116 L1280,1116 M1292,1116 L1324,1116 M1350,1116 L1382,1116 M1395,1116 L1440,1116'),
 ('south','M1236,1231 L1236,1283 L1280,1283 M1292,1283 L1324,1283 M1350,1283 L1382,1283 M1395,1283 L1440,1283 M1440,1245 L1440,1338 L1363,1338 M1279,1283 L1279,1338 L1312,1338 M1400,1283 L1400,1338 M1197,1245 L1236,1245'),
 ('tail','M1197,1401 L1312,1401 M1317,1410 L1317,1500 M1361,1410 L1361,1500')]}
for a,l in H.items():
    for n,d in l: add(a,'houses.'+n,'decorations','rm-s-decoration',d)
for a in re.findall(r'<g id="([^"]+)"',s):
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%a,lambda m:m[1]+''.join(x+'\n' for x in G.get(a,[]))+m[2],s,flags=re.S)
open(P,'w').write(s)
import json
J=json.load(open('scratch/labels0.json'))
ex={l['id'].split(':')[1]:l for l in J['labels']}
w=ex['z752']; w['arrow']={'angle':180.0,'gap':292,'length':84}; w['label'].update(offset=[-312,95],align='center')
w['label']['wrap']=460; ex['z754']['label']['wrap']=400; ex['zmsa']['label']['wrap']=400
r=ex['z754']; r['arrow']={'angle':0.0,'gap':-25,'length':32}; r['label'].update(offset=[-50,-92],align='right')
m=ex['zmsa']; m['arrow']={'angle':90.0,'gap':68,'length':64}; m['label'].update(offset=[44,222],align='left',valign='middle')
def lab(id,t,typ,an,off,note,al='center',lead=None,**k):
    d={'id':id,'type':typ,'anchor':{'map':an},'label':dict(text=t,offset=off,align=al,valign='middle',**k),'note':note}
    if lead:d['leader']=lead
    J['labels'].append(d)
g='gamemap: printed at (%d, %d)'
lab('place.big_bridge','Big Bridge','place',[505,1050],[0,0],g%(450,1047))
lab('place.coronal_esplanade','Coronal Esplanade','door',[1330,1180],[2,5],g%(1352,1184)+'; two types smaller, to fit west of the castle gate')
lab('shop.peacekeepers',"Peacekeepers' Coalition",'building',[765,932],[-105,0],g%(364,654)+'; moved level with its hall: from there the leader ran through the way to Rala Waterways and the corner of a block','right',{'points':[],'shape':'straight','start':'dot'})
lab('shop.scouts',"Scouts' Coalition",'building',[765,1155],[-165,125],g%(372,1460)+'; moved north, so that the leader crosses one street wall only','right',{'points':[[-120,125]],'shape':'elbow','start':'dot'})
lab('shop.library','Celennia Memorial Library','door',[818,1318],[38,96],g%(955,1797)+'; moved beside its building, off the sea',lead={'points':[],'shape':'straight','start':'dot','attach':'top'},wrap=150)
lab('shop.cafe','Café des Larmes','region',[911,953],[103,-55],g%(890,398)+'; moved beside its building: from there the leader crossed the whole town',wrap=112)
lab('shop.auction','Eastern Auction House','door',[1044,1346],[-20,79],g%(1332,1438)+'; moved beside its building: printed over the aqueduct and the hill',lead={'points':[],'shape':'straight','start':'dot','attach':'top'},wrap=100)
lab('region.castle','Adoulin Castle','building',[1848,1051],[-50,70],g%(1794,1120))
json.dump(J,open('out/labels.json','w'),indent=1,ensure_ascii=False)
