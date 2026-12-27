"""Coast, sea and stairs of 54/10. Rewrites out/decor.svg from the placed decor.svg."""
import re
from xml.etree import ElementTree as T
from shapely.geometry import Polygon, LineString, MultiPolygon, Point, box
from shapely.ops import unary_union

# outer coast, traced from the game map (px)
W = [(495,710),(508,732),(532,758),(545,750),(572,769),(588,766),(605,782),(618,782),(638,805),(634,820),(625,830),(625,865),(618,878),(602,878),(592,888),(572,895),(558,888),(542,894),(518,912),(512,928),(525,935),(536,945),(539,960),(565,985),(562,1000),(538,1018),(528,1000),(508,990),(500,970),(480,950),(465,960),(460,974),(440,992),(455,1015),(459,1035),(442,1058),(465,1085),(460,1101),(445,1104),(422,1085),(419,1100),(432,1122),(447,1145),(446,1175),(432,1180),(424,1205),(428,1220),(445,1234),(440,1252),(450,1260),(464,1280),(476,1290),(479,1305)]
SW = [(479,1318),(478,1330),(468,1345),(442,1360),(436,1375),(440,1395),(428,1410),(432,1420),(465,1432),(450,1452),(449,1465),(432,1474),(452,1490),(475,1482),(495,1472),(502,1482),(498,1500),(506,1518),(515,1526),(522,1518),(531,1508),(535,1495),(558,1482),(575,1488),(600,1470),(580,1452),(562,1464),(534,1455),(521,1441),(521,1420),(534,1406)]
NE = [(1308,710),(1305,722),(1285,745),(1280,762),(1285,780),(1298,795),(1300,812),(1318,828),(1335,824),(1344,812),(1358,822),(1376,828),(1382,845),(1405,860),(1411,872),(1415,892),(1408,915),(1404,905),(1385,888),(1372,880),(1362,892),(1352,908),(1342,909),(1325,898),(1305,894),(1292,902),(1282,915),(1250,909),(1238,920),(1220,922),(1209,940),(1215,960),(1224,985),(1219,1002),(1230,1020),(1245,1012),(1248,1022),(1238,1029),(1222,1032),(1222,1042),(1236,1058),(1234,1079)]
WAY_E=[(1260,1090),(1272,1086),(1280,1072),(1279,1058)]  # under the way to 54/1: an edge of the water, no line
E1 = [(1279,1058),(1280,1045),(1285,1025),(1278,1010),(1282,1002),(1295,1018),(1312,1022),(1335,1015),(1346,1004),(1352,1018),(1365,1021),(1351,1035),(1352,1052),(1375,1072),(1398,1088),(1415,1112),(1408,1128),(1414,1149),(1438,1142),(1458,1150),(1472,1146),(1490,1151),(1465,1175),(1468,1192),(1482,1204),(1505,1198),(1540,1231),(1545,1245),(1560,1262),(1566,1271),(1560,1280),(1545,1285),(1548,1305),(1538,1328),(1532,1350),(1522,1366),(1502,1360),(1500,1352),(1504,1340),(1498,1329),(1485,1328),(1472,1340),(1478,1358),(1470,1364),(1455,1350),(1430,1362),(1425,1380),(1414,1390),(1428,1405),(1411,1416),(1416,1432),(1412,1443),(1401,1445)]
SE = [(1398,1451),(1413,1456),(1420,1467),(1432,1472),(1410,1490),(1405,1480),(1380,1485),(1360,1482),(1352,1495),(1355,1512),(1363,1528),(1366,1545),(1358,1556),(1342,1559)]
# short pieces of cliff that close the land behind the two north horns and the bay
PALE=' data-unreached="1"'  # only beside floor nobody reaches (F008)
COAST = dict(west=('passages',W), south_west=('south-west-shore',SW), north_east=('east-shore',NE), east=('east-shore',E1), south_east=('east-shore',SE))

def pts(d): return [tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
def rings(d): return [pts(s) for s in re.split(r'[Zz]',d) if len(pts(s))>2]
root = T.parse('drawing.svg').getroot()
floors=[]; ink=[]; rocks=[]
for e in root.iter():
    d=e.get('d')
    if not d: continue
    l=e.get('data-layer') or ''
    if l.startswith('floor') and 'field' in (e.get('class') or ''):
        g=Polygon()
        for r in rings(d): g=g.symmetric_difference(Polygon(r).buffer(0))
        floors.append(g)
    if l=='walls': ink.append(LineString(pts(d)+(pts(d)[:1] if 'Z' in d else [])))
F=unary_union(floors)

# the area of sea: inside the outer coast; land = every face not reached from a sea seed
north_w=[(495,710),(440,600),(400,64)]; 
hull = Polygon([(0,0),(2048,0),(2048,2048),(0,2048)])
lines = ink+[LineString(c) for _,c in COAST.values()]

CLOSE = dict(horn=('east-shore',[(1191,661),(1197,674),(1192,691)]), point=('east-shore',[(1177,756),(1183,762),(1190,762)]),
  bay=('east-shore',[(1304,1565),(1312,1563),(1320,1569),(1327,1572)]), stern=('passages',[(1249,1088),(1255,1090),(1260,1090)]))
ALL={**COAST,**CLOSE}
NW_EDGE=[(495,710),(470,620),(480,520),(560,450),(650,450),(705,534)]; NW_R=NW_EDGE
NE_EDGE=[(1308,710),(1330,600),(1400,0)]; NE_L=[(1258,512),(1240,470),(1200,0)]
from shapely.ops import polygonize
def seas():
    cuts=[WAY_E,NW_EDGE,NW_R,NE_EDGE,NE_L]
    solid=unary_union([F.buffer(.1)]+[l.buffer(.6) for l in ink]+[LineString(c).buffer(.6) for _,c in ALL.values()]+[LineString(c).buffer(.3) for c in cuts])
    faces=box(0,0,2048,2048).difference(solid)
    seeds=[(600,1150),(560,650),(1300,600),(669,897),(1100,1000),(1200,900),(899,1155),(1451,1208),(487,1424),(1380,1470),(1310,1545),(705,1275),(909,1212),(883,1344),(887,1285),(911,1274),(835,997),(767,981),(960,1058),(899,1170),(770,833),(971,1015),(1029,1087),(1087,1282),(1375,1404),(900,830),(698,1239),(896,960),(1190,1086),(910,1013),(838,1099),(546,1347),(1046,1150),(1220,1101),(1245,1094),(960,740),(980,770),(1090,1200)]
    out=[];hit=[]
    for f in faces.geoms:
        if any(f.contains(Point(s)) for s in seeds): out.append(f)
    return out
if __name__=='__main__':
    S=seas()
    for f in S: print(round(f.area),[round(v) for v in f.bounds])
    w=unary_union([f.buffer(1.6,join_style=2,mitre_limit=2) for f in S]).simplify(.8)
    def path(g):
        o=[]
        for p in getattr(g,'geoms',[g]):
            for r in [p.exterior,*p.interiors]:
                c=[]
                for x,y in list(r.coords)[:-1]:
                    q=(round(min(max(x,0),2048)),round(min(max(y,0),2048)))
                    if not c or c[-1]!=q: c.append(q)
                if len(c)>2: o.append('M'+' L'.join(f'{a},{b}' for a,b in c)+' Z')
        return ' '.join(o)
    line=lambda c:'M'+' L'.join(f'{a},{b}' for a,b in c)
    add={}
    add.setdefault('middle-isles',[]).append(f'<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{path(w)}"/>')
    for k,(a,c) in ALL.items():
        add.setdefault(a,[]).append(f'<path id="coast.{k.replace("_","-")}" data-layer="decorations"{PALE if k in ("horn","point","bay") else ""} class="rm-s-decoration" d="{line(c)}"/>')
    # stairs: (low side, high side) of each flight
    fl=[((669.5,848.5),(674,853),(675.6,842.5),(680.3,847)),((676.4,856.4),(680.6,860.4),(683.5,850),(687.8,854.3)),((653.1,863.6),(657.1,867.5),(647.8,870),(651.4,874.3)),
        ((846.4,1055.4),(850.7,1060),(839.6,1062.1),(843.6,1067.1)),((853.9,1062.1),(858.2,1067.1),(847.5,1069.6),(851.4,1073.9)),((870,1048.6),(873.9,1052.9),(876,1042.5),(880.4,1046.4)),
        ((1194.3,1072.1),(1192.1,1076.8),(1202.1,1076.4),(1199.6,1080.7))]
    for i,(a,b,c,d) in enumerate(fl,1):
        L=((a[0]-c[0])**2+(a[1]-c[1])**2)**.5; n=max(1,round(L/4.6))
        s=' '.join(f'M{a[0]+(c[0]-a[0])*t/n:.1f},{a[1]+(c[1]-a[1])*t/n:.1f} L{b[0]+(d[0]-b[0])*t/n:.1f},{b[1]+(d[1]-b[1])*t/n:.1f}' for t in range(n+1))
        add.setdefault('wrecks',[]).append(f'<path id="stairs.wreck-{i}" data-layer="stairs" class="rm-s-stair" d="{s}"/>')
    for n,x,y,r in [('west',863,1270,90),('east',929,1289,270)]:
        add.setdefault('south-basin',[]).append(f'<use id="drop.{n}-ledge" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({r} {x} {y})"/>')
    s=open('decor.svg').read()
    s=re.sub(r'(<g id="[^"]*"[^>]*>\n).*?(</g>)',r'\1\2',s,flags=re.S)  # empty groups: the placed file is the last decor
    for a,e in add.items():
        s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(e)+'\n',s)
    open('out/decor.svg','w').write(s); T.fromstring(s)
