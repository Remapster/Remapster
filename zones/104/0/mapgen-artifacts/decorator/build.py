import re, json, subprocess, sys
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
D=open('drawing.svg').read()
els=[dict(re.findall(r'([\w-]+)="([^"]*)"',m)) for m in re.findall(r'<path ([^>]*)/>',D)]
def subs(d):
    out=[]
    for s in re.split('M',d)[1:]:
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',s)]
        out.append((list(zip(n[::2],n[1::2])),'Z' in s))
    return out
walls=[];shore={};floors=[]
for e in els:
    for p,z in subs(e['d']):
        c=e.get('class','')
        if 'rm-s-' in c and len(p)>1: walls.append(LineString(p+[p[0]] if z else p))
    if 'water_edge' in e.get('class',''): shore[e['id']]=e['d']
    if e.get('id')=='floor-1':
        S=[Polygon(p).buffer(0) for p,z in subs(e['d'])]; F=S[0]
        for h in S[1:]: F=F.symmetric_difference(h)
W=unary_union(walls)
f=lambda v:('%.0f'%v)
def pd(pts,z=False): return 'M'+' L'.join(f(x)+','+f(y) for x,y in pts)+(' Z' if z else '')
G={k:[] for k in re.findall(r'<g id="([^"]+)"',open('decor.svg').read())}
def add(g,s): G[g].append(s)
def P(g,i,l,c,d,x=''): add(g,f'<path id="{i}" data-layer="{l}" class="{c}"{x} d="{d}"/>')
# water: the area inside the shore lines
P('lake-mechieume','water.lake','water','rm-f-water',shore['wall-29'].rstrip()+' '+shore['wall-30'],' fill-rule="evenodd"')
names={'wall-31':'outpost','wall-39':'outpost','wall-40':'outpost','wall-41':'outpost'}
for i in range(32,39): names[f'wall-{i}']='vadout-brook'
for i in range(42,48): names[f'wall-{i}']='tisaret-river'
for k,g in names.items(): P(g,'water.river-'+k[5:],'water','rm-f-water',shore[k])
pond1=[(652,776),(663,778),(668,785),(666,792),(661,795),(650,791),(647,787),(647,781)]
pond2=[(1292,1160),(1303,1162),(1308,1169),(1306,1176),(1298,1178),(1290,1175),(1287,1171),(1287,1165)]
def smooth(p):
    m=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(p,p[1:]+p[:1])]
    s='M%.0f,%.0f'%m[-1]
    for a,b in zip(p,m): s+=' Q%.0f,%.0f %.0f,%.0f'%(*a,*b)
    return s+' Z'
def grow(p): return list(Polygon(p).buffer(3,join_style=2).exterior.coords)[:-1]
for g,i,p in (('maidens-spring','water.maidens-spring',pond1),('tisaret-river','water.pond-east',pond2)):
    P(g,i,'water','rm-f-pond',smooth(grow(p)))
    P(g,i+'-edge','decorations','rm-s-water_edge',smooth(list(Polygon(p).buffer(1,join_style=2).exterior.coords)[:-1]))
# trail, from the dark road in the texture
A=[(1460,592),(1407,592),(1395,598),(1392,610),(1390,645),(1380,656),(1340,656),(1330,663),(1327,680),(1318,688),(1303,692),(1297,703),(1294,715),(1283,721),(1247,720),(1235,724),(1232,737),(1232,797),(1238,812),(1255,818),(1263,830),(1263,867),(1269,877),(1290,884),(1297,894),(1297,957),(1290,973),(1247,977),(1235,983),(1232,997),(1223,1006),(1213,1007),
 (1200,1007),(1180,1009),(1087,1009),(1075,1003),(1072,987),(1063,977),(1020,975),(1010,968),(1007,952),(995,944),(927,943),(915,935),(910,920),(900,913),(830,912),(818,918),(816,930),(816,1028),(822,1037),(840,1043),(848,1053),(849,1087),(856,1101),(873,1105),(880,1114),(880,1193),(872,1200),(830,1200),(820,1206),(815,1220),(808,1230),(795,1233),(786,1243),(783,1270),(782,1288),(773,1298),(757,1302),(752,1311),(752,1347),(745,1357),(736,1360),(664,1360)]
B=[(1297,945),(1347,945),(1358,937),(1362,920),(1370,912),(1385,910)]
road=unary_union([LineString(A).buffer(4,cap_style=2,join_style=1,resolution=2),LineString(B).buffer(4,cap_style=2,join_style=1,resolution=2)])
ford=box(1192,990,1210,1025)  # the crossing between two parts of the river stays plain floor
parts=[g for g in road.difference(ford).geoms]
for n,g in enumerate(parts): P('batallia-road',f'trail.band-{n+1}','decorations','rm-f-paper',pd(list(g.exterior.coords)[:-1],True))
edge=road.boundary.difference(ford)
ends=unary_union([Point(A[0]).buffer(4.5),Point(A[-1]).buffer(4.5),Point(B[-1]).buffer(4.5)])
from shapely.ops import linemerge
sides=linemerge(edge.difference(ends))
for n,s in enumerate([x for x in getattr(sides,'geoms',[sides]) if x.length>10]):
    P('batallia-road',f'trail.side-{n+1}','decorations','rm-s-trail',pd(s.simplify(.4).coords))
# outpost house
add('outpost','<path id="outpost.house" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1098,1037 L1111,1037 L1111,1047 L1098,1047 Z"/>')
labs=[]
try:
    for b in json.load(open('scratch/boxes.json')): labs.append(box(*b))
except Exception: pass
L=unary_union(labs) if labs else Polygon()
blocked=unary_union([W.buffer(3),road.buffer(1),box(1090,1020,1122,1052)]+[Polygon(p).buffer(4) for p in (grow(pond1),grow(pond2))]+[l.buffer(3) for l in labs])
STEN={'conifer':(29,50,14.5,48),'hill':(36,34,18,32),'mountain':(120,80,60,78),'rock':(28,20,14,18)}
MT=[(2,78),(12,60),(18,50),(24,36),(44,26),(58,8),(70,28),(80,40),(92,24),(104,44),(118,78)]
HL=[(3,32),(13,12),(17.6,3),(26,20),(33,31)]
CO=[(x*.9,y*.9) for x,y in [(12,54),(1.6,41),(12,12),(16,2),(20,12),(30.4,41),(20,54)]]
SH={'conifer':Polygon(CO),'hill':Polygon(HL),'mountain':Polygon(MT)}
def shp(k,x,y):
    w,h,ax,ay=STEN[k]; return affinity.translate(SH[k],x-ax,y-ay)
def use(g,i,k,x,y):
    w,h,ax,ay=STEN[k]; add(g,f'<use id="{i}" data-layer="decorations" href="#rm-{k}" x="{x-ax:.0f}" y="{y-ay:.0f}" width="{w}" height="{h}"/>')
land=F
void=box(560,440,1660,1660).difference(F.buffer(3))
placed=[];trees=[]
def snap(k,x,y,region,r=30,step=3,sep=None):
    c=[(dx*dx+dy*dy,dx,dy) for dx in range(-r,r+1,step) for dy in range(-r,r+1,step) if dx*dx+dy*dy<=r*r]
    for _,dx,dy in sorted(c):
        s=shp(k,x+dx,y+dy)
        if not region.contains(s) or s.intersects(blocked): continue
        if any(s.buffer(1).intersects(q) and k!='conifer' for q in placed): continue
        if k=='conifer' and any(((x+dx-a)**2+(y+dy-c)**2<900 or (abs(x+dx-a)<22 and abs(y+dy-c)<48)) for a,c in trees): continue
        return x+dx,y+dy,s
drop=[];cnt={}
def put(k,x,y,region,g,r=30):
    v=snap(k,x,y,region,r)
    if not v: drop.append((k,x,y)); return
    placed.append(v[2])
    if k=='conifer': trees.append(v[:2])
    cnt[k]=cnt.get(k,0)+1; use(g,f'{k}-{cnt[k]}',k,v[0],v[1])
# ranges and hills the game map draws, on the rock nobody walks (base points)
for x,y in [(992,870),(948,1058)]: put('mountain',x,y,void,'outpost',36)
for x,y in [(980,915),(925,875),(1060,880),(930,1098),(968,1108),(1008,1088),(1025,1045),(868,1005),(1152,815),(1165,846),(1212,882),(1216,912),(1248,942),(1088,938),(1116,972)]: put('hill',x,y,void,'outpost',24)
for x,y in [(1376,724),(1340,758),(1378,775),(1412,775),(1300,775),(1325,800),(1345,820),(1312,842),(1340,878),(1442,782),(1430,800),(1472,870),(1188,645),(1220,625),(1218,672),(1188,712),(1255,650)]: put('hill',x,y,void,'batallia-road',24)
for x,y in [(1218,1165),(1250,1192),(1262,1225),(1295,1255),(1335,1262),(1390,1200),(1405,1225),(1370,1235),(1378,1285)]: put('hill',x,y,void,'tisaret-river',24)
T="""933 617,903 642,922 663,930 718,957 735,982 755,948 773,755 797,772 840,798 860,777 878,887 850,832 888,877 887,917 892,808 910,857 925,905 937,943 920,835 948,1000 575,1048 562,1073 573,1113 602,1130 628,1050 773,1130 740,1097 767,1117 792,1200 727,1180 748,1207 767,1223 813,1243 833,1128 853,1097 883,1130 903,1002 923,1028 940,1197 930,1275 575,1255 597,1303 610,1307 658,1240 698,1272 692,1315 700,1260 738,1270 800,1318 887,1280 903,1330 917,1385 925,1412 613,1407 565,1427 548,1408 572,1465 595,1420 840,1537 847,800 983,833 1015,818 1052,873 1080,862 1117,845 1135,807 1125,858 1172,815 1187,893 1173,850 1212,785 1218,763 1140,707 1150,742 1182,810 1252,765 1262,743 1310,783 1308,698 1270,678 1333,713 1343,652 1367,725 1377,763 1367,692 1393,988 965,1150 987,1223 962,1252 997,1312 965,1062 1068,1027 1105,1095 1103,1072 1127,910 1120,933 1140,962 1187,933 1210,1018 1223,990 1250,1005 1305,983 1323,938 1377,1258 1120,1238 1240,1258 1268,1307 1275,1287 1287,1313 1308,1297 1328,1345 1298,1362 1320,1338 1330,1398 1305,1262 1337,1317 1362,1243 1382,1297 1393,1428 1238,1410 1253,1442 1120,1445 1160,1410 1137,1338 1178,1318 1198,913 1403,983 1413,982 1450,1013 1473,1020 1510,1027 1353,1040 1422,1057 1440,923 1343"""
def area(x,y):
    if y<720 and 885<x<1150: return 'lake-mechieume'
    if x<800 and y<840: return 'maidens-spring'
    if x>1390 and 730<y<910: return 'spore-hollow'
    if x>1170 and y<960: return 'batallia-road'
    if x>1175 and y>1090: return 'tisaret-river'
    if x<900 and y>1100: return 'la-theine-road'
    if x<960 and y>1330: return 'davoi-valley'
    if x>960 and y>1200: return 'vadout-brook'
    return 'outpost'
for r in (24,56):
    todo=T.split(',') if r==24 else [f'{x} {y-26}' for k,x,y in drop if k=='conifer']
    if r>24: drop=[d for d in drop if d[0]!='conifer']
    for t in todo:
        x,y=map(int,t.split()); put('conifer',x,y+26,land,area(x,y),r)
# fallen rocks that close the land beside the lake
for n,(x,y) in enumerate([(932,626),(932,712),(1125,645)]):
    use('lake-mechieume',f'rock-{n+1}','rock',x,y)
s=open('decor.svg').read()
for g,l in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m.group(1)+''.join(x+'\n' for x in l),s)
open('out/decor.svg','w').write(s)
print(cnt,'dropped',len(drop),drop)
