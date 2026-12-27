import json,re,math
from shapely.geometry import *
from shapely.ops import unary_union,linemerge,split,snap
from shapely.validation import make_valid
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
d=json.load(open('walkable.geojson'))
W={f['properties']['piece']:make_valid(shape(f['geometry'])) for f in d['features']}
# --- caves (from the game map, mouths at the data's rock)
C={}
C['cave-g5']=P("602,551 590,551 577,549 562,543 550,547 540,560 533,575 521,590 522,599 535,604 542,612 539,628 546,640 560,646 568,660 576,664 601,663 615,663 637,664 656,656 664,643 681,638 686,625 687,612 679,597 671,588 668,570 661,560 646,554 634,550 615,551 602,551")
C['cave-g6']=P("666,807 640,804 618,808 604,817 582,810 570,805 558,803 551,816 554,835 556,850 551,865 553,888 562,901 577,904 588,922 598,932 599,958 612,970 620,982 623,995 621,1008 631,1016 645,1006 657,992 678,985 690,989 703,984 728,985 743,985 768,986 782,988 798,977 806,958 807,940 799,925 790,913 795,890 793,872 793,857 793,830 785,812 776,794 766,788 750,794 730,801 710,807 680,807 666,807")
C['cave-h7']=P("930,868 944,850 960,846 963,832 970,825 984,832 996,842 1005,856 1007,874 1018,890 1023,905 1024,920 1019,932 1025,946 1021,960 1014,970 1012,985 1000,993 988,997 970,992 955,986 936,984 920,984 900,985 880,984 866,979 848,982 838,972 831,960 831,942 834,928 846,913 853,903 870,901 885,889 900,882 916,876 930,868")
C['cave-g9']=P("743,1127 757,1127 771,1129 784,1112 797,1090 803,1076 815,1068 833,1071 838,1090 841,1120 840,1142 845,1156 851,1169 861,1181 868,1190 876,1197 886,1202 884,1216 876,1232 863,1249 852,1257 845,1275 836,1290 831,1310 826,1330 817,1342 799,1342 787,1328 772,1312 765,1305 743,1304 729,1304 704,1306 690,1303 680,1295 658,1294 654,1280 650,1265 640,1257 624,1259 613,1250 608,1238 617,1226 628,1212 630,1190 630,1168 645,1158 664,1155 682,1141 695,1126 729,1127 743,1127")
C['cave-i8']=P("1282,1032 1262,1023 1250,1019 1236,1018 1222,1012 1208,1010 1198,1004 1184,995 1168,982 1148,970 1134,955 1120,937 1106,929 1090,926 1068,928 1061,935 1060,955 1052,966 1049,984 1050,1000 1058,1012 1063,1030 1064,1048 1064,1063 1068,1080 1069,1096 1064,1110 1064,1125 1065,1150 1060,1168 1046,1177 1052,1187 1068,1181 1085,1175 1113,1176 1127,1176 1150,1178 1166,1174 1178,1176 1191,1177 1214,1177 1226,1171 1246,1173 1260,1164 1270,1155 1282,1150")
C['cave-h10']=P("1057,1250 1045,1238 1033,1231 1018,1235 1000,1243 985,1246 972,1250 962,1259 945,1262 937,1268 935,1290 935,1304 935,1319 935,1344 932,1358 922,1370 922,1384 932,1396 945,1410 960,1420 979,1427 992,1438 1003,1449 1018,1455 1034,1450 1046,1443 1057,1437 1069,1427 1084,1422 1098,1416 1102,1403 1101,1380 1097,1365 1096,1345 1090,1330 1090,1298 1099,1288 1099,1275 1090,1267 1080,1264 1070,1260 1057,1250")
C['cave-j10']=P("1192,1562 1193,1548 1192,1534 1181,1526 1178,1510 1182,1496 1180,1480 1168,1476 1158,1466 1158,1444 1152,1432 1148,1416 1140,1400 1134,1387 1124,1374 1113,1362 1106,1350 1109,1332 1103,1312 1110,1300 1114,1285 1124,1272 1136,1258 1155,1256 1178,1256 1191,1256 1215,1255 1224,1246 1228,1230 1233,1218 1254,1214 1268,1204 1280,1200 1290,1210 1293,1230 1295,1254 1305,1272 1306,1290 1305,1305 1305,1318 1305,1340 1306,1350 1318,1362 1326,1380 1318,1394 1305,1400 1290,1410 1275,1420 1261,1426 1250,1437 1236,1446 1222,1458 1215,1470 1219,1484 1232,1492 1252,1508")
C['cave-k10']=P("1437,1251 1450,1240 1464,1231 1474,1229 1484,1214 1492,1200 1501,1188 1512,1182 1530,1178 1542,1183 1551,1194 1545,1201 1528,1201 1518,1207 1522,1222 1516,1243 1509,1262 1500,1278 1498,1305 1498,1319 1498,1348 1487,1363 1470,1366 1446,1369 1433,1369 1410,1370 1396,1376 1380,1377 1367,1370 1372,1356 1382,1343 1384,1319 1384,1305 1384,1285 1394,1273 1410,1267 1428,1261 1437,1251")
C['cave-f13']=P("681,1672 680,1655 680,1640 680,1624 678,1604 680,1590 692,1582 704,1564 716,1549 738,1550 750,1538 756,1524 768,1517 778,1522 788,1529 806,1522 822,1530 834,1550 850,1560 856,1580 859,1598 860,1625 858,1650 848,1666 836,1674 817,1678 804,1691 793,1700 786,1709 776,1714")
C['cave-g13']=P("870,1726 871,1703 871,1687 875,1660 870,1644 876,1632 875,1608 882,1590 886,1570 875,1550 878,1536 888,1522 894,1512 906,1509 920,1511 936,1511 950,1514 970,1508 982,1494 992,1491 1002,1497 1018,1490 1030,1484 1046,1490 1057,1502 1055,1524 1048,1536 1037,1546 1038,1560 1046,1570 1047,1590 1048,1625 1048,1641 1049,1665 1047,1690 1048,1708")
closeby={'cave-i8':[(1282,1090)],'cave-f13':[(776,1740),(681,1740)],'cave-g13':[(1048,1740),(870,1740)],'cave-j10':[(1252,1560)]}
cave={k:Polygon(v+closeby.get(k,[])).buffer(0) for k,v in C.items()}
built=unary_union(list(cave.values()))
HALL=box(1384,1262,1498,1369)   # drawn by hand
raw=unary_union([W[i] for i in (0,1,2,3)])
pads=[box(615,590,627,606)] if 0 else []
HP=Polygon(P("1384,1305 1408,1305 1408,1290 1398,1290 1398,1276 1424,1276 1424,1280 1434,1280 1434,1270 1431,1262 1446,1262 1447,1270 1447,1280 1456,1280 1456,1290 1434,1290 1434,1300 1472,1300 1472,1305 1498,1305 1498,1319 1472,1319 1472,1322 1464,1322 1456,1322 1456,1328 1427,1328 1427,1334 1464,1334 1464,1322 1472,1322 1472,1344 1447,1344 1447,1369 1433,1369 1433,1366 1411,1366 1411,1357 1399,1357 1399,1319 1384,1319"),[P("1408,1322 1420,1322 1420,1334 1408,1334")])
PAST=[Polygon(P(q)) for q in ("538,438 537,452 540,469 552,480 566,481 566,474 562,474 550,462 550,438","588,1625 588,1639 606,1637 612,1640 618,1641 629,1637 650,1639 650,1626 627,1626 620,1629 605,1625","612,1366 612,1370 622,1382 650,1383 672,1381 672,1369 659,1371 627,1370 620,1364")]
raw=unary_union([raw.difference(HALL),HP,*PAST])
raw=raw.buffer(3,join_style=2,mitre_limit=2).buffer(-5,join_style=2,mitre_limit=2).buffer(2.6,join_style=2,mitre_limit=2)
# --- exits: where the map's floor ends, and the way past
cuts={'z0b0':(box(400,1600,633,1660),box(588,1600,634,1660)),
 'z0b2':(box(560,1350,662,1400),box(612,1350,663,1400)),
 'z0b4':(Polygon([(500,300),(620,407),(520,507),(400,400)]),Polygon([(500,438),(589,438),(519,508),(480,480)])),
 'z0b6':(box(1269,850,1500,1030),box(1268,960,1304,1030)),
 'z0b8':(box(1340,1060,1480,1226),box(1340,1188,1400,1227)),
 'z0ba':(box(1546,1200,1640,1340),box(1545,1270,1580,1340)),
 'z0bc':(box(1468,1400,1560,1500),box(1467,1400,1508,1464)),
 'z0be':(box(1200,1468,1500,1640),box(1254,1467,1330,1520)),
 'z0bg':(box(1147,1540,1260,1620),box(1146,1540,1192,1580))}
R=lambda g:transform_round(g)
def transform_round(g):
    import shapely
    return make_valid(shapely.set_precision(g,1))
cutU=unary_union([a for a,_ in cuts.values()])
def straight(poly):
    """natural outside the caves; built inside: ruled lines, near-axis runs made level"""
    def ring(c):
        ls=LineString(c.coords)
        q=list(Polygon(c).simplify(1.3).exterior.coords)[:-1]
        for _ in range(2):
            n=len(q)
            for i in range(n):
                a,b=q[i],q[(i+1)%n]
                if not built.contains(Point((a[0]+b[0])/2,(a[1]+b[1])/2)): continue
                dx,dy=abs(a[0]-b[0]),abs(a[1]-b[1])
                if dx>5 and dy<.2*dx: m=(a[1]+b[1])/2;q[i]=(a[0],m);q[(i+1)%n]=(b[0],m)
                elif dy>5 and dx<.2*dy: m=(a[0]+b[0])/2;q[i]=(m,a[1]);q[(i+1)%n]=(m,b[1])
        return q
    r=Polygon(ring(poly.exterior),[ring(i) for i in poly.interiors if Polygon(i).area>30]).buffer(0)
    return r
polys=lambda g:[p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>8]
full=unary_union([straight(p) for p in polys(raw)])
full=R(full)
exec(open('scratch/fix.py').read())   # hand edits of `full`
def tidy(r):
    q=list(r.coords)[:-1]; i=0
    while i<len(q) and len(q)>4:
        a,b=q[i],q[(i+1)%len(q)]
        if math.dist(a,b)<3.2:
            j=(i+1)%len(q); p,n2=q[i-1],q[(j+1)%len(q)]
            # keep the point that leaves the long runs level
            q[i]=min((a,b,(a[0],b[1]),(b[0],a[1])),key=lambda c:min(abs(c[0]-p[0]),abs(c[1]-p[1]))+min(abs(c[0]-n2[0]),abs(c[1]-n2[1])))
            q.pop(j); continue
        i+=1
    return q
full=unary_union([Polygon(tidy(p.exterior),[tidy(r) for r in p.interiors]).buffer(0) for p in polys(full)])
full=R(full)
main=full.difference(cutU); main=R(main)
main=unary_union([p for p in polys(main) if p.area>60 ])
ctx={}
for k,(a,b) in cuts.items():
    if b is not None:
        ctx[k]=max(polys(R(full.intersection(b).difference(main))) or [Polygon()],key=lambda p:p.area)
exec(open('scratch/ctx.py').read())
AREAS={'gusgen-tunnel':(0,0,760,760),'west-caves':(0,760,820,1100),'north-landing':(820,760,1048,1040),'north-east-cave':(1048,860,1420,1180),
 'hall':(1384,1180,1700,1520),'east-cave':(1106,1180,1384,1530),'hub-cave':(905,1180,1106,1480),'west-landing':(0,1100,905,1400),'central-tunnels':(820,1040,1048,1180),'south-cave':(868,1480,1260,1740),'south-west-cave':(0,1480,868,1740)}
NAMES={'gusgen-tunnel':'Tunnel to Gusgen Mines','west-caves':'North-west cave','north-landing':'Broken walkway','north-east-cave':'North-east cave','hall':'Timber hall','east-cave':'East cave','hub-cave':'Green cave','west-landing':'West cave','central-tunnels':'Central tunnels','south-cave':'South cave','south-west-cave':'South-west cave'}
out={a:[] for a in AREAS}
def area(g):
    c=g.representative_point() if g.geom_type=='Polygon' else g.interpolate(.5,normalized=True)
    for a,b in AREAS.items():
        if box(*b).contains(c): return a
    return min(AREAS,key=lambda a:box(*AREAS[a]).distance(c))
n={}
def nid(k):
    k=k.split('-')[0]; k={'cave':'wall','context':'floor','hall':'ledge'}.get(k,k)
    n[k]=n.get(k,0)+1; return f'{k}-{n[k]}'
pt=lambda cs:' L'.join(f'{round(x)},{round(y)}' for x,y in cs)
def dpoly(p): return ' '.join('M'+pt(list(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
def add(a,k,layer,cls,dd,extra=''): out[a].append(f'<path id="{nid(k)}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>')
exec(open('scratch/hall.py').read())
# floors, cut at the cave mouths and into areas
walls=[]
edge=unary_union([p.boundary for p in polys(main)])
ctxedge=unary_union([c.buffer(.9,cap_style=3) for c in ctx.values()])
hallopen=MultiLineString(HALLOPEN).buffer(.6)
edge=edge.difference(hallopen)
opens=[]
for k,c in ctx.items():
    opens.append(c.intersection(main.buffer(1.5)).buffer(.8,join_style=2))
edge=edge.difference(unary_union(opens))
for a,b in AREAS.items():
    others=unary_union([box(*AREAS[o]) for o in list(AREAS)[:list(AREAS).index(a)]] or [Polygon()])
    zone=box(*b).difference(others)
    for cls,z in (('rm-f-floor_built',built),('rm-f-floor_field',None)):
        g=main.intersection(zone); g=g.intersection(z) if z is not None else g.difference(built)
        for p in polys(R(g)):
            if p.area>20: add(a,'floor','floor-L0',cls,dpoly(p))
lines=lambda g:[l for l in (g.geoms if hasattr(g,'geoms') else [g]) if l.geom_type=='LineString' and l.length>0]
merge=lambda g:lines(linemerge(MultiLineString(lines(g)))) if len(lines(g))>1 else lines(g)
for cls,g in (('rm-s-wall_built',edge.intersection(built)),('rm-s-wall',edge.difference(built))):
    for l in merge(g):
        if l.length>1.5: add(area(l),'wall','walls',cls,'M'+pt(l.coords)+(' Z' if l.is_ring else ''))
allfloor=unary_union([main,HALLFLOOR,*ctx.values()])
for k,v in C.items():
    for l in merge(LineString(v).difference(allfloor)):
        if l.length>6:
            add(area(Point(cave[k].representative_point()).buffer(1)),k,'walls','rm-s-wall','M'+pt(l.coords)+(' Z' if l.is_ring else ''))
for k,c in ctx.items():
    add(area(c),'context-'+k,'context','rm-f-floor_field',dpoly(c),' data-covered="yes"' if k=='z0be' else '')
s=open('scratch/base.svg').read()
body=''.join(f'<g id="{a}" data-name="{NAMES[a]}">\n'+'\n'.join(v)+'\n</g>\n' for a,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print({a:len(v) for a,v in out.items()},{k:round(c.area) for k,c in ctx.items()})
