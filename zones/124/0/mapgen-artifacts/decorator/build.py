import json,re
def conv(p): return [(round(480+x*.5208),round(600+y*.5208)) for x,y in p]
def P(p,close=True): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
g={k:[] for k in 'jungle swamp-west swamp-north swamp-south caves temple-east temple-south temple-south-east exits'.split()}
# water
def fill(a,i,p): g[a].append(f'<path id="{i}" data-layer="water" class="rm-f-pond" d="{P(p)}"/>')
fill('jungle','water-bloodlet',[(1192,937),(1199,935),(1206,939),(1208,946),(1204,952),(1196,951),(1190,944)])
fill('jungle','water-teardrop',[(1449,1320),(1457,1317),(1465,1323),(1467,1331),(1460,1339),(1451,1337),(1446,1329)])
fill('temple-south-east','water-pond-west',[(1258,1398),(1246,1399),(1239,1402),(1236,1406),(1234,1413),(1227,1416),(1226,1424),(1231,1433),(1236,1435),(1243,1426),(1243,1419),(1254,1417),(1256,1413),(1258,1410)])
fill('temple-south-east','water-pond-east',[(1277,1396),(1280,1392),(1287,1392),(1294,1397),(1299,1402),(1299,1411),(1302,1416),(1302,1421),(1277,1421),(1277,1414),(1286,1414),(1286,1405),(1277,1405)])
# woods, traced on the game map crop
W=dict(
nw=[(320,350),(370,310),(460,300),(580,240),(630,208),(720,230),(800,265),(830,340),(880,390),(890,470),(850,590),(790,550),(750,480),(720,410),(640,430),(560,440),(480,450),(430,400)],
west=[(470,470),(520,450),(530,500),(490,560),(470,630),(420,660),(420,800),(300,870),(240,800),(265,660),(255,580),(330,490),(400,500)],
midwest=[(240,800),(420,800),(560,770),(590,800),(610,890),(500,890),(430,880),(430,960),(400,950),(300,860),(270,920),(210,1010),(270,1040),(260,1240),(210,1270),(90,1240),(80,1080),(110,970),(170,890)],
southwest=[(250,1260),(430,1240),(450,1290),(400,1400),(370,1480),(250,1420)],
mid=[(430,930),(500,960),(510,1050),(560,1100),(640,1140),(830,1060),(750,940),(745,880),(800,870),(920,1010),(990,1060),(1000,1100),(850,1160),(880,1250),(840,1290),(770,1200),(700,1190),(560,1350),(470,1290),(430,1230),(480,1150)],
small=[(340,1540),(420,1490),(490,1480),(505,1560),(430,1620),(330,1580)],
isle=[(720,1360),(800,1300),(870,1310),(870,1370),(810,1415),(740,1400)],
north=[(900,270),(970,205),(1040,220),(1070,310),(1060,400),(1130,470),(1120,540),(1060,600),(1090,640),(1160,580),(1230,540),(1300,570),(1320,680),(1270,720),(1100,720),(1000,690),(1000,620),(900,580),(950,520),(950,380)],
northeast=[(1260,220),(1350,180),(1430,145),(1590,125),(1710,200),(1640,295),(1440,345),(1390,400),(1400,480),(1640,510),(1650,620),(1670,700),(1660,770),(1730,790),(1780,860),(1700,940),(1580,890),(1480,830),(1470,640),(1500,560),(1440,550),(1320,560),(1220,480),(1220,420),(1150,350),(1170,300),(1270,300)],
spring=[(1270,730),(1360,720),(1480,770),(1440,810),(1300,830),(1290,860),(1290,790)],
centre=[(1070,970),(1140,940),(1240,1010),(1210,1070),(1090,1190),(1040,1150),(1060,1060)],
heart=[(1200,1250),(1240,1150),(1290,1130),(1370,1190),(1390,1280),(1330,1360),(1220,1330)],
south=[(705,1640),(760,1540),(880,1580),(960,1600),(1080,1600),(1150,1610),(1230,1620),(1345,1700),(1220,1770),(1160,1710),(1080,1770),(1010,1810),(860,1690),(720,1660)],
east=[(1690,1290),(1680,1150),(1690,1080),(1830,1110),(1960,1180),(2080,1290),(2060,1420),(1990,1520),(1880,1600),(1800,1730),(1790,1690),(1830,1590),(1710,1480),(1740,1420),(1650,1300)])
for k,p in W.items(): g['jungle'].append(f'<path id="wood-{k}" data-layer="decorations" class="rm-s-wood" data-tree="canopy" d="{P(conv(p))}"/>')
S={'canopy':(60,56,30,54),'palm':(48,52,24,50)}
def st(kind,i,x,y,s=1,m=0,a='jungle'):
    w,h,ax,ay=[round(v*s,1) for v in S[kind]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    g[a].append(f'<use id="{i}" data-layer="decorations" href="#rm-{kind}" x="{round(x-ax,1)}" y="{round(y-ay,1)}" width="{w}" height="{h}"{t}/>')
for n,(x,y,s,m) in enumerate([(795,1428,1,0),(832,1444,1.07,1),(962,1410,.95,0),(1124,1398,1,1),(1186,1492,1,1),(1356,1482,1.06,0),(1392,1500,.95,1),(1284,1234,1.05,1),(1328,1224,.95,0),(1320,1262,1,0)]): st('canopy',f'tree-{n+1}',x,y,s,m)
for n,(x,y,s,m,a) in enumerate([(743,955,.92,0,'swamp-north'),(815,1064,.95,1,'swamp-north'),(1100,1044,1,0,'swamp-south')]): st('palm',f'palm-{n+1}',x,y,s,m,a)
# stairs
c=0
def tr(a,x0,y0,x1,y1):
    global c;c+=1
    g[a].append(f'<path id="stair-{c}" data-layer="stairs" class="rm-s-stair" d="M{x0},{y0} L{x1},{y1}"/>')
for y0,y1 in((1107,1113),(1139,1145),(1159,1165)):
    for x in(1244,1248,1252): tr('temple-east',x,y0,x,y1)
for x0,x1 in((1012,1018),(1043,1050),(1062,1069)):
    for y in(1340,1344,1348): tr('temple-south',x0,y,x1,y)
for y in(1404,1408,1412,1416): tr('temple-south-east',1271,y,1277,y)
for x0,x1 in((1299,1306),(1318,1324)):
    for y in(1436,1440,1444): tr('temple-south-east',x0,y,x1,y)
# Mount Yuhtunga, crop px (x3 at 640,300), lifted 24 px off the ways to Ifrit's Cauldron
def m(p): return [(round(640+x/3),round(300+y/3-24)) for x,y in p]
faces=[[(975,590),(950,650),(800,740),(720,880),(660,950),(760,1040),(820,1150),(900,1070),(940,960),(880,920),(790,1010),(860,880),(960,740),(970,850),(1020,960),(1070,1130),(1140,1010),(1080,880),(1040,760),(1010,650)],
[(800,700),(720,730),(620,820),(530,910),(570,910),(660,850),(740,780)],
[(1050,650),(1080,740),(1180,840),(1210,930),(1260,980),(1310,960),(1250,870),(1190,780),(1120,710)],
[(475,920),(400,960),(310,1020),(260,1100),(360,1040),(450,970)],
[(660,980),(580,1030),(530,1130),(600,1110),(640,1050)],
[(1465,700),(1410,770),(1310,830),(1350,880),(1420,820),(1460,770)],
[(1440,860),(1390,920),(1350,1000),(1410,960),(1440,910)]]
g['jungle'].append('<path id="mount-yuhtunga-faces" data-layer="landmarks" class="rm-f-canopy" d="'+' '.join(P(m(f)) for f in faces)+'"/>')
import math
def brush(p,w=5):  # ridge line as a tapering stroke, thin at both ends
    q=m(p);n=len(q);L=[];R=[]
    for i,(x,y) in enumerate(q):
        a=q[max(i-1,0)];b=q[min(i+1,n-1)];d=math.hypot(b[0]-a[0],b[1]-a[1])
        h=w/2*math.sin(math.pi*(i+.35)/(n-.3)) if 0<i<n-1 else .3
        nx,ny=-(b[1]-a[1])/d*h,(b[0]-a[0])/d*h
        L.append((round(x+nx,1),round(y+ny,1)));R.append((round(x-nx,1),round(y-ny,1)))
    return P(L+R[::-1])
ridges=[[(520,890),(580,820),(630,790),(680,715),(760,685),(805,650),(850,675),(890,640),(930,575),(970,560),(1000,580),(1055,565),(1085,620),(1130,685),(1180,700),(1230,750),(1270,830),(1310,900),(1350,950)],
[(975,590),(940,660),(860,710),(790,770),(720,860),(650,940)],
[(980,600),(1010,680),(1050,800),(1110,920),(1150,1010)],
[(250,1110),(300,1030),(370,970),(430,945),(470,905),(500,950),(550,1010)],
[(1290,820),(1350,785),(1410,720),(1465,660),(1520,710),(1590,770),(1640,790),(1720,860)],
[(1340,1000),(1390,900),(1445,835),(1500,890),(1550,910),(1600,970),(1640,1010)],
[(760,1190),(850,1160),(900,1110),(940,1085),(980,1140)],
[(940,860),(880,930),(830,1000),(790,1030)]]
g['jungle'].append('<path id="mount-yuhtunga" data-layer="landmarks" class="rm-f-ink_deco" d="'+' '.join(brush(r) for r in ridges)+'"/>')
s=open('scratch/decor.base.svg').read()
for k,v in g.items(): s=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda mm:mm[1]+'\n'.join(v)+('\n' if v else ''),s)
open('out/decor.svg','w').write(s)
# labels
L=json.load(open('scratch/labels.base.json'));by={l['id'].split(':')[-1]:l for l in L['labels']}
def ex(k,a,ang,off,al,va='middle',ln=60,wrap=320,why=''):
    l=by[k];l['anchor']={'map':a};l['arrow']={'angle':ang,'gap':8,'length':ln}
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap)
    l['note']='exits: '+l['note'].split(': ',1)[1]+'; '+why
r='arrow moved to the end of the drawn road'
ex('z3g0',[668,848],180,[-84,24],'right',why=r)
ex('z3g4',[520,1214],180,[-80,-38],'right',why=r)
ex('z3g6',[584,1408],180,[-80,0],'right',why=r)
ex('z3ge',[1076,1436],90,[-23,71],'center','top',ln=50,why=r)
ex('z3gc',[1264,1532],90,[0,80],'center','top',ln=52,why=r)
ex('z3gi',[1340,1172],0,[80,-22],'left',wrap=420,why=r)
ex('z3gm',[1412,944],0,[80,-12],'left',why=r)
ex('z3g8',[844,696],180,[-80,-20],'right',wrap=420,why=r)
ex('z3ga',[1174,632],0,[80,0],'left',wrap=420,why=r)
N=L['labels']
def add(i,t,a,txt,off,al,note,lead=None):
    d=dict(id=i,type=t,anchor={'map':a},label=dict(text=txt,offset=off,align=al,valign='middle'),note=note)
    if lead:d['leader']=lead
    N.append(d)
add('water.bloodlet-spring','water_name',[1199,944],'Bloodlet\nSpring',[269,-206],'center','gamemap: printed at (1468, 721); water-names.json; 17 px down off the grid line at y 704',{'points':[[150,-206]],'shape':'straight','start':'dot'})
add('water.teardrop-spring','water_name',[1457,1328],'Teardrop\nSpring',[267,-18],'center','gamemap: printed at (1724, 1327); water-names.json; 17 px up off the grid line at y 1344',{'points':[[60,-18]],'shape':'straight','start':'dot'})
add('place.outpost','place',[1184,1056],'Outpost',[336,0],'left','gamemap: printed at (1518, 1110); moved up so that its leader clears the eastern temple',{'points':[[60,0]],'shape':'straight','start':'dot'})
add('relief.mount-yuhtunga','relief_name',[966,452],'Mount Yuhtunga',[0,-30],'center','gamemap: printed at (966, 451); moved up off the grid line at y 448')
json.dump(L,open('out/labels.json','w'),indent=1)
