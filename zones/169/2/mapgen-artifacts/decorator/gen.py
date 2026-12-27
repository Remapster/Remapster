import re
G={}
def add(g,s): G.setdefault(g,[]).append(s)
n={}
def tread(g,name,x0,y0,x1,y1):
    k=n[name]=n.get(name,0)+1
    add(g,f'<path id="stair.{name}.{k}" data-layer="stairs" class="rm-s-stair" d="M{x0},{y0} L{x1},{y1}"/>')
def V(g,name,xs,y0,y1):   # treads across a way that runs east-west
    for x in xs: tread(g,name,x,y0,x,y1)
def H(g,name,ys,x0,x1):
    for y in ys: tread(g,name,x0,y,x1,y)
R=lambda a,b,s=4: range(a,b+1,s)
# way from Windurst Walls
H('entrance','entrance-north',R(774,794),986,998); tread('entrance','entrance-north',998,794,989,804)
V('entrance','entrance-middle',R(998,1014),794,806); V('entrance','entrance-middle-east',R(1031,1047),794,806)
tread('entrance','entrance-middle-east',1050,806,1059,797)
H('entrance','entrance-south',R(806,826),1050,1062)
# ways
V('north-west-way','north-west-way',R(937,961),986,998)
V('furnished-room','furnished-way',R(965,985),988,995)
H('furnished-room','loft',(995,999),1002,1006)
H('east-way','east-way',R(1029,1053),1178,1190)
H('south-west-link','south-west-link',R(1157,1181),794,806)
V('south-way','south-way',R(867,891),1306,1318)
H('north-west-link','north-west-link',R(1064,1088),858,870)
V('middle-way','middle-way',R(1059,1083),1178,1190)
H('middle-hall','middle-hall-west',R(1123,1143),922,934); H('middle-hall','middle-hall-west-low',R(1160,1176),922,934)
tread('middle-hall','middle-hall-west-low',934,1178,924,1188)
V('middle-hall','middle-hall-south',R(934,954),1178,1190); V('middle-hall','middle-hall-south-low',R(960,984),1178,1190)
V('ramp','ramp-north',R(994,1014),1050,1062); V('ramp','ramp-north-low',R(1031,1047),1050,1062)
tread('ramp','ramp-north-low',1050,1062,1059,1053)
H('ramp','ramp-east',(1062,1067,1072,1078,1083),1050,1062); H('ramp','ramp-east-low',R(1088,1112),1050,1062)
# canals
V('north-canal','canal-north',R(934,950),856,863); V('south-canal','canal-south',R(970,986),1313,1320)
H_=0
V('west-canal','canal-west',R(806,822),1051,1061); V('middle-canal','canal-middle',R(1126,1142),1179,1189)
H('east-canal','canal-east',R(970,986),1179,1189)
V('north-canal','bed-north',(911,916),859,869); V('south-canal','bed-south',(1004,1009),1307,1317)
H('west-canal','bed-west',(1039,1044),795,805); H('middle-canal','bed-middle',(1196,1201),1115,1125)
V('east-canal','bed-east',(1196,1201),987,997)
# big halls: the east hall, and the same turned for the west hall
def hall(x0,y0,x1,y1,name):
    tread('east-hall','east-hall-'+name,x0,y0,x1,y1)
    tread('west-hall','west-hall-'+name,y0-256,x0,y1-256,x1)
for x in (1182,1186,1221,1227,1233,1239,1257,1263,1269,1275,1310,1314): hall(x,1085,x,1091,'middle')
for x in (1219,1224,1229,1234,1262,1267,1272,1277):
    hall(x,1046,x,1053,'side'); hall(x,1123,x,1130,'side')
for x in (1213,1277):
    for y in (1054,1058,1118,1122): hall(x,y,x+6,y,'cross')
for x in (1196,1292):
    for y in (1081,1085,1091,1095): hall(x,y,x+8,y,'short')
for y in (1075,1079,1097,1101): hall(1240,y,1256,y,'bed')
# round halls: the north-west one, and the same turned by 180 degrees
def rnd(x0,y0,x1,y1,name):
    tread('north-west-hall','north-west-hall-'+name,x0,y0,x1,y1)
    tread('south-east-hall','south-east-hall-'+name,1920-x0,2176-y0,1920-x1,2176-y1)
for t in (890,895,900,905): rnd(t,982,t,991,'north'); rnd(t,1057,t,1066,'south')
for t in (1018,1023,1028,1033): rnd(854,t,863,t,'west'); rnd(929,t,938,t,'east')
for a,b,c,d in ((-4,-9,-7,-15),(-1,-10,-2,-15),(2,-10,3,-15)):
    rnd(896+a,1024+b,896+c,1024+d,'round'); rnd(896+b,1024+a,896+d,1024+c,'round')
# landmarks
add('warp-room','<path id="warp-pad" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1049,918 L1063,918 L1063,932 L1049,932 Z"/>')
add('warp-room','<path id="warp-pad.top" data-layer="landmarks" class="rm-s-detail" d="M1053,922 L1059,922 L1059,928 L1053,928 Z"/>')
for g,i,x,y,u in (('north-tunnel','north',864,736,0),('east','',0,0,0),('south-tunnel','east',1248,1248,0),('south-tunnel','south',1056,1376,0),
  ('small-tunnel','middle',928,1248,0),('west-tunnel','west-1',672,1248,0),('west-tunnel','west-2',480,1120,0),('west-tunnel','west-3',480,1184,0)):
    if i: add(g,f'<circle id="pillar.{i}" data-layer="landmarks" class="rm-f-paper rm-s-building"'+(' data-unreached="1"' if u else '')+f' cx="{x}" cy="{y}" r="6"/>')
s=open('out/decor.svg').read()
for g in re.findall(r'<g id="([^"]+)"',s):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+''.join(e+'\n' for e in G.get(g,[]))+m[2],s,count=1,flags=re.S)
assert all(f'<g id="{g}"' in s for g in G if g!='east')
open('out/decor.svg','w').write(s); print(sum(map(len,G.values())))
