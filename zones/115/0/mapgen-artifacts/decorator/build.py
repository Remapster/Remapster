import re,json
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
D=open('drawing.svg').read()
def w(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,D).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
w57,w60,w63,w66,w12=map(w,('wall-57','wall-60','wall-63','wall-66','wall-12'))
s=w12.index((665,1350)); e=w12.index((819,1446)); a=w12.index((1093,1448)); b=w12.index((1159,1414))
west=[(672,0),(0,0),(0,2048),(560,2048)]+w60[::-1]+w12[s:e][::-1]+w57[::-1][1:]
east=[(774,2048),(2048,2048),(2048,1788)]+w66[::-1]+w12[a:b][::-1]+w63[::-1][1:]
P=lambda r:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in r)+' Z'
for r in(west,east): print('valid',Polygon(r).is_valid,Polygon(r).area)
main=[(1264,560),(1271,571),(1261,586),(1215,586),(1205,596),(1205,609),(1197,618),(1182,618),(1174,628),(1174,641),(1166,650),(1087,650),(1078,660),(1078,704),(1068,714),(1025,714),(1014,724),(1012,760),(1007,784),(1002,800),(1003,832),(1012,862),(1012,895),(1002,926),(1010,938),(1056,938),(1066,948),(1066,1022),(1074,1034),(1092,1035),(1102,1041),(1099,1056),(1099,1132),(1090,1141),(1075,1142),(1066,1151),(1067,1185),(1071,1200),(1077,1215),(1077,1280),(1071,1295),(1066,1312),(1066,1325),(1057,1333),(1042,1334),(1034,1343),(1034,1357),(1024,1365),(897,1365),(865,1355),(786,1355),(777,1342),(779,1311),(786,1301),(801,1301),(810,1291),(810,1279),(818,1269),(897,1269),(906,1259),(906,1246),(915,1237),(1024,1238),(1034,1229),(1034,1215),(1041,1206),(1071,1200)]
rd=[main,[(1071,1295),(1092,1300),(1105,1296)],
[(1092,1035),(1102,1041),(1122,1046),(1153,1045),(1162,1037),(1162,1020),(1173,987),(1183,970),(1252,971),(1263,976),(1279,981),(1310,971),(1329,975)],
[(1263,976),(1259,994),(1268,1022),(1264,1040)],
[(1007,784),(989,778),(947,778),(938,769),(937,755),(926,745),(895,756),(862,757),(832,746),(799,745),(772,757),(754,758),(746,767),(746,802),(758,832),(756,880)]]
def ch(p):
    q=[p[0]]
    for u,v in zip(p,p[1:]): q+=[(.75*u[0]+.25*v[0],.75*u[1]+.25*v[1]),(.25*u[0]+.75*v[0],.25*u[1]+.75*v[1])]
    return q+[p[-1]]
R=unary_union([LineString(ch(p)).buffer(3.6) for p in rd]).simplify(.7)
assert R.geom_type=='Polygon'
road=' '.join(P(list(r.coords)[:-1]) for r in [R.exterior,*R.interiors])
T=json.load(open('style/stencils.json'))
def use(n,i,x,y,k=1,m=0):
    sw,sh=T[n]['size_px'];ax,ay=T[n]['anchor_px']
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-{n}" x="{x-ax*k:g}" y="{y-ay*k:g}" width="{sw*k:g}" height="{sh*k:g}"{t}/>'
def tower(i,x,y):
    # forked top, slim trunk, flared foot, base on y
    pts=[(-14,0),(-8,-7),(-5,-17),(-5,-22),(-11,-29),(-11,-36),(-6,-31),(0,-26),(5,-31),(10,-36),(11,-29),(5,-21),(5,-16),(8,-7),(14,0)]
    return (f'<path id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{P([(x+a*.88,y+b*.88) for a,b in pts])}"/>\n'
            f'<path id="{i}-lines" data-layer="landmarks" class="rm-s-detail" d="M{x-4},{y-18} L{x},{y-15} L{x+4},{y-18} M{x-2},{y-3} L{x-1},{y-9} M{x+3},{y-3} L{x+1},{y-9}"/>')
def stone(i,p): return f'<path id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{P(p)}"/>'
G={
'coast':[f'<path id="water.bastore-sea" data-layer="water" class="rm-f-water" d="{P(west)}"/>',f'<path id="water.pamtam-straits" data-layer="water" class="rm-f-water" d="{P(east)}"/>'],
'starfall-fields':[f'<path id="road" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="{road}"/>',
 use('palm','palm.starfall',1150,792,1.05),
 use('hill','hill.n1',1205,574,.95),use('hill','hill.n2',1077,634),use('hill','hill.rock',1244,653,.9),
 use('hill','hill.e1',1293,765,.95,1),use('hill','hill.w1',963,820,.92),use('hill','hill.w2',940,837,1,1),
 use('hill','hill.s1',1048,922,1.05),use('hill','hill.s2',1081,926,.9,1),use('hill','hill.s3',1166,922,1.05,1),use('hill','hill.s4',1200,926,.9),
 use('hill','hill.s5',1268,956,.95)],
'west-valley':[use('palm','palm.w1',784,738),use('palm','palm.w2',740,768,.9,1),use('palm','palm.w3',783,824,1.05,1),use('hill','hill.v1',824,724,.92)],
'south-fields':[use('hill','hill.c1',1141,1084,.92),use('hill','hill.c2',1172,1109,.95,1),
 use('hill','hill.p1',1018,1106,1.1),use('hill','hill.p2',986,1124,.95,1),use('hill','hill.p3',1032,1131,.95,1),use('hill','hill.p4',1004,1150,1.05),use('hill','hill.p5',972,1190,1),use('hill','hill.p6',1002,1184,.95,1),
 use('hill','hill.p8',957,1293,1.1),use('hill','hill.p9',909,1325),use('hill','hill.p10',937,1327,.9,1),use('hill','hill.p11',993,1311,1.1,1),use('hill','hill.p7',1025,1290,.95),
 use('hill','hill.c3',847,1329,.95),use('hill','hill.c4',1104,1408,.95,1)],
'northwest-tower':[tower('tower.northwest',816,516)],
'southwest-tower':[tower('tower.southwest',778,1392)],
'east-tower':[tower('tower.east',1216,1011)],
'stone-circle':[stone('stone.1',[(1135,1202),(1139,1200),(1143,1204),(1143,1209),(1139,1207)]),stone('stone.2',[(1140,1212),(1144,1212),(1145,1216),(1144,1220),(1141,1220)]),stone('stone.3',[(1140,1223),(1142,1225),(1141,1228),(1137,1231),(1135,1230),(1136,1226)])],
}
S=open('scratch/decor.empty.svg').read()
for g,l in G.items():
    S,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(l)+'\n',S); assert n==1
open('out/decor.svg','w').write(S)
