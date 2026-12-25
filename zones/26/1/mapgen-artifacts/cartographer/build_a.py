import re
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union, polygonize
import math
M=lambda pts:[(x,2048-y) for x,y in pts]
def P(p): return ' '.join(f'{x},{y}' for x,y in p)
G={}
names={'ring':'Ring','shaft-stairs':'Shaft Stairs','west-way':'West Way','north-street':'North Street','south-street':'South Street','north-hall':'North Hall','south-hall':'South Hall','northeast-hall':'Northeast Hall','southeast-hall':'Southeast Hall','east-way':'East Way','low-way':'Low Way','northeast-shop':'Northeast Shop','south-shop':'South Shop'}
for k in names:G[k]=[]
n=[0]; used=set()
def line(a,p,id=None,layer='walls',cls='rm-s-wall',extra=''):
    if not id: n[0]+=1; id=f'wall-{n[0]}'
    assert id not in used,id; used.add(id)
    closed=p[0]==p[-1]
    G[a].append(f'<{"polygon" if closed else "polyline"} id="{id}" data-layer="{layer}" class="{cls}" points="{P(p[:-1] if closed else p)}"{extra}/>')
f=[0]
def floor(a,g,layer='floor-L0',cls='rm-f-floor_field',extra=''):
    if not hasattr(g,'geoms'): g=Polygon(g) if isinstance(g,list) else g
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<8: continue
        f[0]+=1
        d=''.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z' for r in [q.exterior,*q.interiors])
        G[a].append(f'<path id="floor-{f[0]}" data-layer="{layer}" class="{cls}" fill-rule="evenodd" d="{d}"{extra}/>')
# --- ring
rout=[(912,1117),(930,1100),(939,1094),(942,1080),(935,1061),(919,1051),(915,1038),(915,1014),(921,988),(924,977),(941,952),(961,938),(978,938),(1000,930),(1024,927),(1045,930),(1060,936),(1076,942),(1088,937),(1096,937)]
rs=[(1096,1111),(1088,1109),(1076,1108),(1058,1117),(1044,1121),(1028,1121),(1008,1116),(985,1110),(966,1106),(954,1108),(944,1122),(930,1137)]
line('ring',rout,'wall-t4663d'); line('ring',rs)
re_=[(1112,952),(1109,958),(1107,970),(1115,989),(1119,1005),(1120,1024),(1119,1043),(1115,1059),(1107,1077),(1109,1090),(1112,1096)]
# shaft: west and south edge of the ring, then the stair's own edges
sw=[(1056,1082),(1044,1089),(1036,1081),(1022,1075),(1012,1080),(1004,1089),(988,1086),(975,1073),(961,1052),(954,1036),(955,1012),(963,985),(975,971),(992,963),(998,967)]
si=[(998,967),(1018,977),(1036,980),(1052,988),(1063,1000),(1069,1012),(1070,1030),(1065,1046),(1055,1055),(1053,1072),(1056,1082)]
so=[(1031,958),(1046,962),(1065,975),(1077,991),(1087,1006),(1092,1022),(1093,1036),(1088,1050),(1077,1062),(1064,1074),(1056,1082)]
line('ring',sw,'wall-t2f772'); line('shaft-stairs',si); line('ring',so,'wall-te0eca')
stair=Polygon(si[:-1]+so[::-1])
floor('shaft-stairs',stair)
ringf=Polygon(rout[1:]+[(1112,952)]+re_[1:]+rs[:10]).difference(Polygon(sw[:-1]+si[:-1])).difference(stair)
floor('ring',ringf)
floor('west-way',[rout[1],rout[0],rs[-1],rs[-2],rs[-3],rout[2]])
floor('west-way',[(912,1117),(882,1146),(888,1160),(898,1166),(914,1152),(930,1137)],'context',extra=' data-covered="yes"')
# way on at the stair's foot, under the ring
for q in ([(1059,1079),(1072,1094)],[(1071,1068),(1084,1083)]): line('shaft-stairs',q,layer='walls-hidden')
# --- halves
for s,m in (('north',lambda p:p),('south',M)):
    S=s=='south'; st=s+'-street'; h=s+'-hall'; e=s+'east-hall'
    N=[(1096,937),(1114,914),(1140,888),(1158,874),(1176,869),(1234,869),(1248,867),(1266,850),(1262,836),(1252,828),(1252,823)]
    line(st,m(N),'wall-t3d3a3' if S else 'wall-tfb249')
    N2=[(1252,815),(1252,795),(1262,784),(1284,779),(1305,780),(1314,785),(1319,796),(1316,826),(1318,845)]
    line(h,m(N2),'wall-te94c8' if S else None)
    So=[(1112,952),(1161,906),(1177,897),(1246,897),(1253,903),(1257,918),(1259,932),(1276,953),(1290,959),(1316,961),(1326,969)]
    pitE=[(1318,845),(1315,866),(1318,884),(1317,908),(1318,928)]
    rim=[(1294,835),(1294,872),(1296,890),(1288,904),(1286,914),(1290,925),(1297,932),(1307,934),(1318,928)]
    line(h,m(rim),'wall-t49ade' if S else 'wall-tb4f46'); line(h,m(pitE))
    rock=[(1317,908),(1304,920),(1291,929)]
    line(h,m(rock))
    # hidden walls of the low way
    hw=[(1288,904),(1272,917),(1259,932)]; he=[(1291,929),(1284,939),(1276,953)]
    line('low-way',m(hw),layer='walls-hidden'); line('low-way',m(he),layer='walls-hidden')
    patch=[(1259,932),(1276,953),(1291,929),(1290,925),(1286,914),(1288,904),(1272,917)]
    floor(h,m(patch),'floor-L1')
    hallp=Polygon(N[:]+N2+pitE[1:]+[(1326,969)]+So[:-1][::-1])
    holes=[Polygon(patch),Polygon([(1317,908),(1304,920),(1291,929),(1297,932),(1307,934),(1318,928)])]
    hp=hallp.difference(unary_union(holes))
    from shapely import affinity
    F=(lambda g: affinity.affine_transform(g,[1,0,0,-1,0,2048])) if S else (lambda g:g)
    east=[(1318,845),(1328,845),(1336,833),(1346,831)]
    e2=[(1354,831),(1382,832),(1392,838),(1396,848),(1398,870),(1398,886)]
    e3=[(1398,894),(1395,910),(1388,918),(1347,924),(1342,931),(1341,952),(1348,972),(1351,990),(1351,1024)]
    line(e,m(east),'wall-t8f0cb' if S else 'wall-t86c4c')
    line(e,m(e2),'wall-ta6815' if S else 'wall-t85dc8')
    if not S: E3=e3
    ep=Polygon(east+e2+e3[:6]+[(1326,969),(1318,928)]+pitE[1:-1][::-1])
    bs=[((1363,1147),7),((1370,1190),8)] if S else [((1370,866),8),((1357,908),8)]
    b=[]
    for i,((cx,cy),r) in enumerate(bs):
        p=[(round(cx+r*math.cos(t*math.pi/3+.3)),round(cy+r*math.sin(t*math.pi/3+.3)*.95)) for t in range(6)]
        line(e,p+p[:1],'wall-taa1d9' if S and i else None); b.append(Polygon(p))
    eg=ep if not S else F(ep)
    eg=eg.difference(unary_union(b))
    floor(e,eg)
    # street / hall split at the arch
    split=1234
    from shapely.geometry import box
    hg=F(hp)
    floor(st,hg.intersection(box(0,0,split,2048))); floor(h,hg.intersection(box(split,0,2048,2048)))
    c=[(1252,813),(1220,813),(1220,826),(1252,826)]
    floor(h,m(c),'context','rm-f-floor_built',' data-covered="yes"')
line('southeast-hall',[(1398,1154),(1395,1138),(1388,1130),(1347,1124),(1342,1117),(1341,1096),(1348,1076),(1351,1058),(1351,1024)][:],'wall-tf9807')
line('northeast-hall',E3,'wall-taab7c')
# inner block between the streets
line('ring',re_)
So_n=So; So_s=M(So)
line('north-street',So_n); line('south-street',So_s,'wall-t64d3f')
line('east-way',[(1326,969),(1326,1079)])
line('ring',[(1106,1096),(1106,1097)][:1]*0 or [(1106,1096),(1106,1096)]) if 0 else None
floor('east-way',[(1326,969),(1341,952),(1348,972),(1351,990),(1351,1058),(1348,1076),(1341,1096),(1326,1079)])
# low way
lw=[(1259,932),(1250,945),(1248,960),(1250,992),(1240,1003),(1237,1014),(1237,1034),(1240,1045),(1250,1056),(1248,1088),(1250,1103),(1259,1116)]
le=[(1276,953),(1273,961),(1273,996),(1288,999),(1296,1005),(1300,1022),(1296,1045),(1288,1050),(1273,1053),(1273,1087),(1276,1095)]
line('low-way',lw,'wall-td4525'); line('low-way',le,'wall-t448d2')
lb=[]
for (cx,cy),r in (((1267,1031),6),((1280,1012),5)):
    p=[(round(cx+r*math.cos(t*math.pi/3+.2)),round(cy+r*math.sin(t*math.pi/3+.2))) for t in range(6)]
    line('low-way',p+p[:1]); lb.append(Polygon(p))
und=[(1259,932),(1272,917),(1288,904),(1286,914),(1290,925),(1291,929),(1284,939),(1276,953)]
low=unary_union([Polygon(lw+le[::-1]),Polygon(und),Polygon(M(und))]).difference(unary_union(lb))
floor('low-way',low)
# shops
def rooms(a,parts):
    f[0]+=1
    d=' '.join('M'+' L'.join(f'{x},{y}' for x,y in p) for p in parts)
    G[a].append(f'<path id="floor-{f[0]}" data-layer="interiors" class="rm-s-room" data-sub-area="{a}" d="{d}"/>')
rooms('northeast-shop',[[(1398,883),(1422,883),(1422,870),(1435,858),(1453,858),(1453,851),(1488,851),(1501,864),(1501,873)],
 [(1501,881),(1501,884),(1492,890),(1492,908),(1486,915),(1455,915)],[(1447,915),(1443,915),(1443,902),(1429,902),(1422,896),(1398,896)]])
rooms('south-shop',[[(1344,1217),(1344,1242),(1338,1248),(1338,1263),(1325,1263),(1325,1299),(1331,1311),(1351,1312),(1355,1320),(1359,1320)],
 [(1367,1320),(1378,1320),(1388,1310),(1388,1272),(1382,1272),(1382,1254),(1370,1242),(1357,1242),(1357,1217)]])
for a,p in (('northeast-hall',[(1344,832),(1344,800),(1357,800),(1357,832)]),('southeast-hall',[(1398,1152),(1430,1152),(1430,1165),(1398,1165)]),
 ):floor(a,p,'context','rm-f-floor_built',' data-covered="yes"')
for a,p in (('northeast-shop',[(1501,870),(1533,870),(1533,883),(1501,883)]),('northeast-shop',[(1445,915),(1458,915),(1458,947),(1445,947)]),('south-shop',[(1357,1320),(1370,1320),(1370,1352),(1357,1352)])):
    floor(a,p,'context','rm-f-floor_built',' data-covered="yes"')
for a,q in (('northeast-shop',[(1501,871),(1525,871)]),('northeast-shop',[(1501,883),(1525,883)]),('northeast-shop',[(1445,915),(1445,939)]),('northeast-shop',[(1457,915),(1457,939)]),('south-shop',[(1357,1320),(1357,1344)]),('south-shop',[(1369,1320),(1369,1344)])):
    line(a,q,layer='walls-hidden',cls='rm-s-wall_built')
for a,q in (('north-hall',[(1252,813),(1228,813)]),('north-hall',[(1252,826),(1228,826)]),('south-hall',[(1252,1235),(1228,1235)]),('south-hall',[(1252,1222),(1228,1222)]),('northeast-hall',[(1344,831),(1344,807)]),('northeast-hall',[(1357,831),(1357,807)]),('southeast-hall',[(1398,1152),(1422,1152)]),('southeast-hall',[(1398,1165),(1422,1165)])):
    line(a,q,layer='walls-hidden',cls='rm-s-wall_built')
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>\n'
body='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'\n</svg>'))
