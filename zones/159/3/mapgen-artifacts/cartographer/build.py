import re,math
from shapely.geometry import Polygon,box,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge
from lxml import etree
B=box
def arc(cx,cy,r,a0,a1,n):
    return [(round(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(cy+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
P=[]
# way in from the zone line, stairs, west hall
P+=[Polygon([(813,883),(893,883),(901,885),(907,891),(909,899),(909,973),(883,973),(883,909),(813,909)])]
def hall(x0,y0,ox0,oy0,ox1,oy1,ix0,iy0,ix1,iy1,door):
    P.append(B(x0,y0,x0+102,y0+102).difference(B(ox0,oy0,ox1,oy1)));P.append(B(ix0,iy0,ix1,iy1));P.append(B(*door))
hall(845,973,871,999,921,1049,880,1008,912,1040,(871,1018,880,1030))
hall(1101,845,1127,871,1178,921,1136,880,1168,912,(1146,871,1158,880))
hall(1485,973,1511,999,1561,1049,1520,1008,1552,1040,(1552,1018,1561,1030))
P+=[B(883,1075,909,1152),Polygon([(883,1134),(878,1139),(875,1145),(874,1152),(875,1159),(878,1165),(883,1170),(909,1170),(914,1165),(917,1159),(918,1152),(917,1145),(914,1139),(909,1134)]),
 Polygon([(883,1170),(909,1170),(909,1197),(906,1202),(902,1206),(896,1207),(890,1206),(886,1202),(883,1197)])]
# junction, ring corridor
P+=[B(947,1011,1011,1037),Polygon([(1101,883),(1027,883),(1019,885),(1013,891),(1011,899),(1011,1149),(1013,1157),(1019,1163),(1027,1165),(1229,1165),(1229,1139),(1037,1139),(1037,1042),(1042,1037),(1045,1031),(1046,1024),(1045,1017),(1042,1011),(1037,1006),(1037,909),(1101,909)])]
P+=[B(1107,1130,1133,1139),B(1171,1130,1197,1139),B(1104,1104,1136,1130),B(1168,1104,1200,1130)]
P+=[B(1229,1101,1306,1178),Polygon([(1267,1101),(1267,1011),(1485,1011),(1485,1037),(1293,1037),(1293,1101)])]
for x in (1360,1424): P+=[B(x,976,x+32,1002),B(x+3,1002,x+29,1046),B(x,1046,x+32,1072)]
P+=[B(1203,883,1523,909),Polygon([(1262,909),(1267,914),(1273,917),(1280,918),(1287,917),(1293,914),(1298,909)]),B(1267,794,1293,883),B(1254,742,1306,794)]
P+=[Polygon([(1523,883),(1549,883),(1549,973),(1523,973)])]
P+=[Polygon([(1523,1075),(1549,1075),(1549,1139),(1559,1139),(1559,1165),(1537,1165),(1530,1162),(1526,1158),(1523,1150)])]
P+=[B(1139,947,1165,960)]
halls=unary_union(P)
# garden
path=Polygon([(1107,960),(1197,960),(1197,985),(1165,985),(1165,1006),(1177,1006),(1177,1030),(1170,1043),(1152,1043),(1152,1018),(1146,1018),(1146,973),(1107,973)])
half=[(1107,960),(1107,1005),(1120,1005),(1125,1001),(1127,992),(1127,1041),(1131,1049),(1138,1056),(1146,1061),(1152,1062)]
mir=lambda q:[(2304-x,y) for x,y in q]
garden=Polygon(half+mir(half)[::-1])
lawn=garden.difference(path)
halls=halls.union(garden)  # F003: laid floor over the whole garden
pondwall=[(1107,1005),(1107,1037),(1109,1051),(1114,1060),(1122,1069),(1131,1076),(1141,1079),(1152,1080)]
pondwall=pondwall+mir(pondwall)[::-1][1:]
ledW=[(1107,1005),(1120,1005),(1125,1001),(1127,992)]
# cave (natural), cut at the zone line 1553,1167 - 1586,1181
cave=Polygon([(1559,1139),(1568,1140),(1580,1143),(1587,1149),(1591,1156),(1588,1167),(1581,1174),(1575,1185),(1564,1194),(1549,1201),(1530,1204),(1520,1200),(1512,1189),(1503,1178),(1492,1172),(1470,1170),(1452,1171),(1438,1181),(1430,1190),(1427,1207),(1392,1220),(1391,1208),(1398,1197),(1407,1183),(1411,1170),(1420,1158),(1433,1151),(1446,1140),(1460,1135),(1475,1134),(1490,1140),(1503,1151),(1514,1157),(1524,1165),(1535,1173),(1549,1174),(1556,1171),(1559,1165)])
assert cave.is_valid and garden.is_valid
seam=((1420,1158),(1438,1181))
pts=list(cave.exterior.coords)[:-1];a,b=pts.index((1438,1181)),pts.index((1420,1158))
caveL0=Polygon(pts[:a+1]+pts[b:])
caveC=cave.difference(caveL0)
entry=unary_union([B(640,928,685,954),B(659,883,685,954),B(659,883,749,909),B(723,883,749,954),B(723,928,813,954),B(787,883,813,954),B(787,883,813,909)])
# walls = edges of the floor, less openings
def cuts(line,*bs):
    for b in bs: line=line.difference(b)
    return line
halls_e=cuts(halls.boundary,B(812.5,883.1,813.5,908.9),B(1558.5,1139.1,1559.5,1164.9),B(1107.1,960.1,1196.9,1070))
halls_e=halls_e.union(LineString([(1107,960),(1107,973)])).union(LineString([(1197,960),(1197,985)]))
gard=[LineString([(1107,973),(1107,1005)]),LineString([(1197,985),(1197,1005)])]
cv=cuts(caveL0.boundary,B(1558.5,1139.1,1559.5,1164.9),LineString([(1420.09,1158.12),(1437.91,1180.88)]).buffer(.1))
jamb=[((1360,1002),(1370,1002)),((1382,1002),(1392,1002)),((1360,1046),(1370,1046)),((1382,1046),(1392,1046)),((1424,1002),(1434,1002)),((1446,1002),(1456,1002)),((1424,1046),(1434,1046)),((1446,1046),(1456,1046)),
((1104,1130),(1114,1130)),((1126,1130),(1136,1130)),((1168,1130),(1178,1130)),((1190,1130),(1200,1130)),
((1254,794),(1273,794)),((1287,794),(1306,794)),((1229,1101),(1273,1101)),((1287,1101),(1306,1101)),((1229,1139),(1229,1145)),((1229,1159),(1229,1165))]
halls_e=unary_union([halls_e]+[LineString(j) for j in jamb])
areas=[('entrance','Entrance corridor',B(600,860,1000,960)),('west-hall','West hall',B(800,960,980,1112)),('south-end','Round end south of the west hall',B(800,1112,980,1230)),('junction','Junction and stairs',B(980,800,1075,1230)),
('north-hall','North hall',B(1075,800,1230,953)),('garden','Walled garden',B(1075,953,1230,1095)),('library-corridor','Corridor to the library',B(1075,1095,1229,1230)),('library','Library',B(1229,1095,1330,1230)),
('north-room','North room and round junction',B(1230,700,1330,960)),('broken-corridor','Corridor past the broken edge',B(1330,860,1600,960)),('east-chambers','Corridor with four chambers',B(1240,960,1470,1095)),('east-hall','East hall',B(1470,960,1640,1101)),('cave','Stairs and cave to Den of Rancor',B(1330,1101,1640,1260))]
traced=[(m[1],LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])])) for m in re.finditer(r'<path id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read())]
used=set();n=[0];out={a[0]:[] for a in areas}
def d(co,close=False):
    return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in co)+(' Z' if close else '')
def pid(l):
    best=None
    for i,t in traced:
        if i in used: continue
        s=l.intersection(t.buffer(4)).length
        if s>.5*min(l.length,t.length) and s>8 and (not best or s>best[0]): best=(s,i)
    if best: used.add(best[1]);return best[1]
    n[0]+=1;return 'wall-%d'%n[0]
def wall(a,l,cls='rm-s-wall_built',id=None):
    l=l.simplify(.3) if not l.is_ring else l
    out[a].append('<path id="%s" class="%s" data-layer="walls" d="%s"/>'%(id or pid(l),cls,d(list(l.coords)[:-1] if l.is_ring else l.coords,l.is_ring)))
def parts(g):
    g=linemerge(g) if g.geom_type.startswith('Multi') or g.geom_type=='GeometryCollection' else g
    return [g] if g.geom_type=='LineString' else [x for x in g.geoms if x.length>.6]
used.add('wall-t5d4bd')
whole=[l.simplify(.3) for l in parts(unary_union([halls_e]+gard))]
segs=[LineString(q) for l in whole for q in zip(l.coords,list(l.coords)[1:])]
def area(q):
    m=q.interpolate(.5,normalized=True)
    return min(areas,key=lambda a:a[2].distance(m))[0]
for a,_,b in areas:
    mine=[q for q in segs if area(q)==a]
    if mine:
        for l in sorted(parts(MultiLineString(mine)),key=lambda l:-l.length): wall(a,l)
wall('garden',LineString(pondwall)); wall('garden',LineString(ledW),id='ledge-1'); wall('garden',LineString(mir(ledW)),id='ledge-2')
wall('broken-corridor',LineString([(1384,883),(1384,890),(1386,894),(1386,909)]),id='ledge-t5d4bd')
for l in parts(cv): wall('cave',l,'rm-s-wall')
def fl(a,g,layer,cls):
    for p in getattr(g,'geoms',[g]):
        n[0]+=1
        dd=' '.join(d(list(r.simplify(.3).coords)[:-1],True) for r in [p.exterior,*p.interiors])
        out[a].insert(0,'<path id="floor-%d" class="%s" data-layer="%s" fill-rule="evenodd"%s d="%s"/>'%(n[0],cls,layer,' data-covered="no"' if layer=='context' else '',dd))
fl('entrance',halls,'floor-L0','rm-f-floor_built');fl('entrance',entry,'context','rm-f-floor_built')
n[0]+=2  # floor-37, floor-38 are gone; the later ids stay
fl('cave',caveL0,'floor-L0','rm-f-floor_field');fl('cave',caveC,'context','rm-f-floor_field')
s=open('drawing.svg').read();h=s[:s.index('</defs>')+7]
open('out/drawing.svg','w').write(h+'\n'+'\n'.join('<g id="%s" data-name="%s">\n%s\n</g>'%(a,nm,'\n'.join(out[a])) for a,nm,_ in areas)+'\n</svg>\n')
