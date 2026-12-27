import json, math
from shapely.geometry import *
from shapely.ops import unary_union, linemerge, nearest_points, snap
from shapely import set_precision
P=lambda s:[tuple(float(v) for v in p.split(',')) for p in s.split()]
poly=lambda s:Polygon(P(s)).buffer(0)
fs=json.load(open('walkable.geojson'))['features']
pc={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in fs}
els={}
AR=[]
def area(k,name):
    if k not in els: els[k]=[]; AR.append((k,name))
n={'wall':0,'floor':0,'trail':0}
def path(g,close=None):
    out=[]
    def ring(c,cl):
        pts=[]
        for x,y in c:
            p=(round(x),round(y))
            if not pts or pts[-1]!=p: pts.append(p)
        if cl and len(pts)>1 and pts[0]==pts[-1]: pts=pts[:-1]
        if len(pts)<(3 if cl else 2): return
        out.append('M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if cl else ''))
    for h in getattr(g,'geoms',[g]):
        if h.geom_type=='Polygon':
            ring(h.exterior.coords,True)
            for i in h.interiors: ring(i.coords,True)
        elif h.geom_type in('LineString','LinearRing'):
            ring(h.coords,h.coords[0]==h.coords[-1])
    return ' '.join(out)
def add(a,layer,cls,g,kind,extra=''):
    if kind=='trail': kind='wall'
    if g.is_empty: return
    for h in (getattr(g,'geoms',[g])):
        if h.is_empty or h.geom_type=='Point': continue
        d=path(h)
        if not d: continue
        n[kind]+=1
        els[a].append(f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    L=[h for h in getattr(g,'geoms',[]) if h.geom_type in('LineString','LinearRing')]
    m=linemerge(L) if len(L)>1 else L[0] if L else LineString()
    return [m] if m.geom_type=='LineString' else list(m.geoms)
for k,v in [('zazalda-west','Zazalda west canyons'),('zazalda-east','Zazalda east canyons'),('zazalda-south','Zazalda south canyon'),('ramparts','Ramparts'),('tunnels','Tunnels'),('vozold','Vozold Island'),('west-islet','West islet'),('south-islet','South islet'),('far-land','Far coasts')]: area(k,v)
# ---- ramparts
circ=lambda x,y,r=8.5:Point(x,y).buffer(r,4)
R1=unary_union([poly('934,962 953,962 960,958 960,941 970,941 970,966 974,975 983,983 1013,983 1013,993 994,993 976,993 969,992 961,984 960,976 953,971 934,971'),circ(928,967),circ(985,993)])
R2=unary_union([poly('995,1030 1005,1030 1005,1049 1009,1052 1009,1066 996,1067 988,1073 986,1077 974,1077 974,1070 977,1062 983,1057 991,1055 995,1049'),circ(1000,1024)])
R3=unary_union([poly('1089,966 1099,966 1099,985 1103,991 1110,992 1118,998 1120,1009 1127,1013 1177,1013 1184,1009 1184,976 1188,969 1196,966 1201,967 1200,975 1194,985 1194,1041 1184,1041 1184,1026 1177,1022 1127,1022 1120,1026 1120,1104 1111,1104 1111,1015 1106,1006 1100,1001 1071,1001 1071,991 1086,991 1089,985'),circ(1094,960),circ(1152,1017,9),circ(1184,992),circ(1120,1043),circ(1120,1069)])
def arc(cx,cy,r,a0,a1,k=6): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/k)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
def ramp(c,r0,r1,a0,a1,foot):
    # outer edge line from the band round the turret, then on to the foot
    o=LineString(arc(*c,r1,a0,a1)+[foot]); return o
ramps=[]  # (outer line, inner foot line, opening box)
ramps.append((LineString(arc(928,967,16,20,90)+[(928,990)]),LineString([(921,974),(921,988)]),box(935.5,969,942,973.5)))
ramps.append((LineString(arc(1000,1024,16,125,180)+[(984,1012)]),None,box(992,1031,998,1036.5)))
ramps.append((LineString(arc(1094,960,14,130,180)+[(1080,951)]),None,box(1086,967,1092,972)))
ramps.append((LineString(arc(1152,1017,17,196,270)+[(1164,1000)]),None,box(1136.5,1010,1143.5,1015)))
ramps.append((LineString(arc(1152,1017,17,20,90)+[(1141,1034)]),None,box(1160.5,1020,1167.3,1024)))
RAM=unary_union([R1,R2,R3])
# ---- main island floor
W=unary_union([pc[i] for i in (0,2,3,4,5,6,7)]+[RAM,poly('1488,776 1522,774 1522,788 1492,787'),poly('1194,1106 1206,1106 1207,1136 1194,1134'),LineString([(1488,785),(1487,812),(1490,838)]).buffer(5.5)]).difference(box(1547,740,1557,751.5))
W=W.buffer(2.6,join_style=2).buffer(-5.0,join_style=2).buffer(2.4,join_style=2)
W=max(W.geoms,key=lambda g:g.area) if W.geom_type!='Polygon' else W
W=Polygon(W.exterior,[r for r in W.interiors if Polygon(r).area>400]).simplify(1.6).buffer(0)
masks={
'A':'836,780 858,780 858,845 836,845',
'B':'866,760 890,760 890,844 866,844',
'D':'866,885 904,885 904,877.5 950,877.5 950,903 934,903 934,911.5 866,911.5',
'E':'966,888 1004,888 1004,925 966,925',
'F':'998,934 1034,934 1034,952 998,952',
'G':'1255,956 1322,956 1322,947.5 1350,947.5 1350,946 1368,946 1368,962 1340,962 1340,992 1255,992',
'H':'1402,964 1433,964 1433,1007 1402,1007',
'I':'1218,1013 1243,1013 1243,1113 1211,1113 1211,1094 1180,1094 1180,1113 1164,1113 1164,1060 1218,1060',
'M':'1416,838 1480,838 1480,868 1416,868',
'N':'1497,934 1505,934 1505,864 1532,864 1532,960 1497,960',
'O':'1562,866 1622,866 1622,894 1562,894',
'Q':'1442,664 1470,664 1470,713 1442,713'}
M={k:poly(v) for k,v in masks.items()}
open_=W.difference(unary_union(list(M.values())))
open_=[g for g in getattr(open_,'geoms',[open_]) if g.area>250]
open_=set_precision(unary_union(open_),1.0)
mouth=unary_union([LineString(P(s)) for s in ['838,845 852,845','868,885 885,885','934,903 950,903','966,888 990,888','1004,898 1004,925','1034,930 1034,953','1255,956 1275,956','1350,962 1368,962','1402,960 1402,985','1220,1013 1237,1013','1211,1096 1211,1113','1416,868 1434,868','1480,836 1480,860','1508,864 1528,864','1497,936 1497,956','1562,866 1562,890','1442,713 1470,713']])
Wt=W.buffer(-2.5).buffer(4.5).buffer(-2).simplify(2.6).buffer(0)
cov={k:Wt.intersection(m) for k,m in M.items()}
under=[(poly('874,840 885,840 891,845 909,845 917,850 918,879 909,879 909,860 903,853 888,852 876,846'),[P('876,844 888,852 903,853 909,860 909,878'),P('885,838 891,845 909,845 917,850 918,877')]),
 (poly('1328,940 1364,940 1364,950 1328,950'),[P('1328,949 1330,941 1360,940 1364,946')]),
 (poly('1416,1005 1428,1005 1428,1017 1417,1017'),[P('1416,1006 1417,1017'),P('1428,1006 1428,1017')])]
L1=set_precision(unary_union([pc[i].buffer(2).buffer(-2).simplify(1.5) for i in (2,3,4,5)]),1.0).intersection(open_)
def reg(c):
    x,y=c.x,c.y
    if y>1096 or (y>1062 and x<1100): return 'zazalda-south'
    return 'zazalda-east' if x>1235 else 'zazalda-west'
L0=open_.difference(L1).difference(RAM)
# split floors by region
for k,b in {'zazalda-west':box(0,0,1290,1062),'zazalda-south':box(0,1062,1262,2048),'zazalda-east':box(1290,0,2048,1062).union(box(1262,1062,2048,2048))}.items():
    for g in lines(LineString()) : pass
    q=L0.intersection(b)
    for g in getattr(q,'geoms',[q]):
        if g.geom_type=='Polygon' and g.area>3: add(k,'floor-L0','rm-f-floor_field',g,'floor')
    q=L1.intersection(b)
    for g in getattr(q,'geoms',[q]):
        if g.geom_type=='Polygon' and g.area>3: add(k,'floor-L1','rm-f-floor_field',g,'floor')
# ramparts: gate spans on the upper level
gates=[box(939,955,949,978),box(990,1035,1010,1045),box(1084,971,1104,981),box(1131,1005,1141,1030),box(1163,1005,1173,1030)]
G=unary_union(gates)
for g in (R1,R2,R3):
    g=g.intersection(open_.buffer(.6)); lo=g.difference(G); hi=g.intersection(G)
    for h in getattr(lo,'geoms',[lo]):
        if h.geom_type=='Polygon': add('ramparts','floor-L0','rm-f-floor_built',h,'floor')
    for h in getattr(hi,'geoms',[hi]):
        if h.geom_type=='Polygon': add('ramparts','floor-L0','rm-f-floor_field',h,'floor'); add('ramparts','floor-L1','rm-f-floor_built',h,'floor')
rockb=open_.boundary
def rl(g): return unary_union(lines(g))
rwall=RAM.boundary.difference(unary_union([r[2] for r in ramps])).intersection(open_.buffer(1.5))
rbuf=RAM.boundary.buffer(2.2)
BLK=[poly('1070,925 1082,925 1082,931 1070,931'),poly('1095,925 1108,925 1108,931 1095,931'),poly('1122,1053 1139,1053 1139,1059 1122,1059'),poly('1153,1053 1170,1053 1170,1059 1153,1059')]
for l in lines(rwall):
    if l.length>4: add('ramparts','walls','rm-s-wall_built',l.simplify(.6),'wall')
for o,i,_ in ramps:
    add('ramparts','walls','rm-s-wall_built',o.simplify(.5),'wall')
for b in BLK:
    for l in lines(b.boundary.intersection(open_.buffer(-.5))): add('ramparts','walls','rm-s-wall_built',l,'wall')
for g,v in zip(gates,(1,0,0,1,1)):
    x0,y0,x1,y1=g.bounds
    for s in ([(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)]) if v else ([(x0,y0),(x1,y0)],[(x0,y1),(x1,y1)]):
        add('ramparts','walls-hidden','rm-s-wall_built',LineString(s).intersection(RAM),'wall')
# natural walls
nat=rockb.difference(mouth.buffer(1.3)).difference(rbuf)
for l in lines(nat):
    if l.length>5: add(reg(l.interpolate(.5,normalized=True)),'walls','rm-s-wall',l,'wall')
natw=nat
# tunnels
def trail(p,mouths,hid=False):
    b=p.boundary.difference(mouths)
    for l in lines(b):
        if l.length>5: add('tunnels','walls','rm-s-trail',l.simplify(1.5),'trail')
ends=unary_union([LineString(P(s)) for s in ['838,789 858,789','870,766 890,766','1003,934 1003,952','1412,1007 1433,1007','1618,866 1618,892','1445,672 1468,672','1160,1108 1180,1108','903,877.5 918,877.5','1327,947.5 1364,947.5','1350,946 1366,946','872,844 890,844']])
stop=unary_union([mouth.buffer(2.5),ends.buffer(2.5),open_.buffer(2.5)])
for k,g in cov.items():
    if k=='F': g=g.intersection(box(1003,0,2048,2048))
    if k=='O': g=g.intersection(box(0,0,1618,2048))
    if k=='A': g=g.intersection(box(0,789,2048,2048))
    if k=='Q': g=g.intersection(box(0,672,2048,2048))
    if k=='I': g=g.difference(box(1160,1098,1185,1120)).union(box(1164.5,1097,1173.5,1108)).buffer(0)
    if k=='B': g=g.intersection(box(0,766,2048,2048))
    g=set_precision(g,1.0)
    for h in getattr(g,'geoms',[g]):
        if h.geom_type!='Polygon' or h.area<12: continue
        add('tunnels','floor-L0','rm-f-paper',h,'floor')
        trail(h,stop)
for p,ls in under:
    add('tunnels','floor-L0','rm-f-paper',p,'floor')
    for l in ls: add('tunnels','walls-hidden','rm-s-trail',LineString(l),'trail')
def ctx(s,a='tunnels',w=None,covd='yes'):
    g=poly(s) if w is None else LineString(P(s)).buffer(w,cap_style=2,join_style=1,quad_segs=2)
    add(a,'context','rm-f-paper',set_precision(g,1.0),'floor',f' data-covered="{covd}"')
ctx('848,789 850,772 846,760 834,751 816,750',w=4.5)
ctx('880,766 883,756 894,750 906,751 913,758 914,768',w=4.5)
ctx('1003,944 988,944 980,950 977,960',w=4.5)
ctx('1614,878 1644,878',w=4.5)
ctx('1170,1107 1170,1116 1163,1122 1138,1121',w=4.5)
ctx('1456,672 1457,661 1472,657 1488,657',w=4.5)
# ---- Vozold
V=[]
Ncoast=P('436,739 448,744 460,755 468,765 471,778 481,787 492,784 496,774 494,763 499,751 493,742 491,730 499,719 510,712 521,705 525,693 535,684 546,681 558,688 566,699 569,712 581,717 600,714 616,715 628,722 634,736 650,744 660,756 666,773 680,779 692,790 697,804 692,816 696,828 692,842 682,850 670,856 658,858')
Nrock=P('658,858 657,846 656,832 649,821 638,815 627,819 621,827 614,824 615,812 620,802 616,791 604,786 598,780 597,768 594,756 585,750 570,748 556,750 540,747 529,752 525,764 527,778 524,790 530,804 527,816 517,820 500,817 484,814 472,820 466,830 468,842 462,850 446,848 430,848 416,850 407,853 405,862 396,862 394,850 396,832 398,812 396,796 402,784 416,786 428,780 432,766 431,750 436,739')
NV=Polygon(Ncoast+Nrock[1:]).buffer(0)
Scoast=P('362,1078 361,1088 356,1098 345,1103 332,1114 330,1122 340,1138 357,1146 364,1158 376,1169 394,1174 412,1172 430,1174 448,1174 457,1182 458,1196')
Srock1=P('458,1196 470,1200 486,1202 498,1209 512,1208'); Srock2=P('512,1199 504,1196 498,1180 500,1164 494,1148 498,1130 494,1114 501,1102 488,1098 470,1102 452,1104 440,1100 434,1086 439,1066 438,1050 442,1040 436,1031 428,1036 411,1036 406,1030')
Srock3=P('397,1030 394,1037 397,1045 406,1048 414,1044 426,1046 428,1052 426,1062 428,1072 416,1072 408,1067 398,1068 388,1073 376,1076 362,1078')
SV=Polygon(Scoast+Srock1[1:]+Srock2+Srock3).buffer(0)
for g in (NV,SV): add('vozold','floor-L0','rm-f-floor_field',g,'floor')
def wl(a,pts,cls='rm-s-wall',layer='walls'): add(a,layer,cls,LineString(pts),'wall')
wl('vozold',Ncoast)
i=Nrock.index((621,827)); j=Nrock.index((405,862)); 
wl('vozold',Nrock[:i+1]); wl('vozold',Nrock[i+1:j+1]); wl('vozold',Nrock[j+1:])
wl('vozold',Scoast); wl('vozold',Srock1); wl('vozold',Srock2); wl('vozold',Srock3)
wl('vozold',P('658,858 661,870 660,886 665,902 676,906 686,914 692,925 704,936 716,948 723,960 716,970 702,984 692,996 688,1008 672,1016 662,1030 648,1038 632,1046 628,1058 630,1074 624,1090 612,1104 604,1116 598,1130 602,1144 598,1156 603,1170 598,1190 585,1206 572,1216 566,1236 562,1254 556,1274 542,1286 526,1298 514,1316 500,1335 491,1318 480,1300 468,1282 452,1269 440,1254 430,1236 426,1220 426,1210 433,1200 446,1192 458,1196'))
wl('vozold',P('362,1078 345,1074 334,1064 322,1054 306,1038 290,1034 272,1012 284,996 278,980 262,962 232,950 210,938 206,928 228,908 254,894 272,874 288,852 290,838 284,824 296,814 318,808 344,788 368,766 392,744 396,730 404,720 418,714 430,722 436,739'))
def tun(ls,extra=[],clip=None):
    return unary_union([LineString(P(s)).buffer(4.5,cap_style=2,join_style=1,quad_segs=2) for s in ls]+extra)
T1=tun(['401,862 400,886 401,912','452,912 443,910 401,912 378,914 368,924 368,1000 376,1008 392,1010 401,1018 402,1030','368,944 414,944 425,947 432,960 434,972 442,976 482,976','452,912 484,912'],[Point(464,912).buffer(12.5,3),Point(464,976).buffer(12.5,3)])
T2=tun(['618,825 608,820 598,814 592,804 592,780'])
T3=tun(['512,1203 527,1203','564,1167 545,1168 534,1172 527,1184 527,1239'])
def vt(g,ends):
    g=set_precision(g.simplify(.8),1.0); add('vozold','floor-L0','rm-f-paper',g,'floor')
    e=unary_union([LineString(P(s)).buffer(1.6) for s in ends]+[NV.buffer(.5),SV.buffer(.5)])
    for l in lines(g.boundary.difference(e)):
        if l.length>4: add('vozold','walls','rm-s-trail',l,'trail')
vt(T1,['395,862 407,862','396,1030 408,1030','484,906 484,918','482,970 482,982'])
vt(T2,['612,822 624,829','586,780 598,780'])
vt(T3,['512,1197 512,1209','564,1161 564,1173','521,1239 533,1239'])
ctx('484,912 520,912 528,918 529,928','vozold',4.5); ctx('482,976 492,976 498,970 498,952 490,944','vozold',4.5)
ctx('592,780 589,773 581,769 562,768','vozold',4.5); ctx('564,1167 570,1171 571,1182 562,1195','vozold',4.5); ctx('527,1239 527,1256 534,1264 546,1265','vozold',4.5)
# ---- islets
ic=P('790,1124 800,1129 810,1136 818,1146 823,1160'); ir=P('823,1160 812,1169 800,1168 790,1171 785,1178'); ir2=P('776,1178 774,1168 776,1160 783,1152 784,1140 785,1131 790,1124')
F=Polygon(ic+ir[1:]+ir2[:-1]); add('west-islet','floor-L0','rm-f-floor_field',F,'floor')
for l in (ic,ir,ir2,P('823,1160 832,1162 842,1166 850,1174 856,1184 854,1200 857,1212 852,1226 838,1236 822,1240 806,1237 790,1241 774,1237 760,1228 754,1212 748,1200 745,1184 748,1170 744,1158 748,1144 744,1130 748,1116 754,1106 764,1098 776,1098 786,1106 789,1116 790,1124')): wl('west-islet',l)
g=Polygon(P('776,1178 785,1178 787,1186 789,1196 787,1206 779,1206 779,1196 780,1187')); add('west-islet','floor-L0','rm-f-paper',g,'floor')
for s in ('776,1178 780,1187 779,1196 779,1206','785,1178 787,1186 789,1196 787,1206'): add('west-islet','walls','rm-s-trail',LineString(P(s)),'trail')
ctx('783,1206 784,1213 790,1219 808,1220','west-islet',4)
sc=P('1127,1514 1128,1507 1132,1498 1140,1486 1150,1481 1162,1479'); sr=P('1162,1479 1169,1488 1168,1500 1169,1512 1170,1521 1162,1524 1150,1521 1136,1522 1127,1514')
add('south-islet','floor-L0','rm-f-floor_field',Polygon(sc+sr[1:-1]),'floor')
for l in (sc,sr,P('1162,1479 1162,1468 1166,1458 1176,1451 1188,1450 1199,1456 1205,1466 1205,1482 1209,1496 1207,1508 1216,1513 1228,1520 1237,1532 1236,1544 1229,1554 1217,1561 1205,1572 1190,1588 1178,1606 1153,1618 1136,1598 1122,1580 1114,1558 1104,1548 1098,1536 1102,1522 1112,1514 1127,1514')): wl('south-islet',l)
# ---- coasts of the main island, ends brought onto the floor's walls
walls=unary_union([nat,rwall])
def coast(a,s,e0=False,e1=False):
    p=P(s)
    for f,i in ((e0,0),(e1,-1)):
        if f:
            q=nearest_points(Point(p[i]),nat)[1]; print('snap',p[i],'->',round(q.x),round(q.y),round(q.distance(Point(p[i])),1)); p[i]=(q.x,q.y)
    wl(a,p)
coast('zazalda-west','746,446 734,474 716,494 692,503 670,497 655,500 649,520 652,545 664,560 678,570 684,588 706,600 712,626 714,650 728,662 745,676 764,688 778,700 780,730 784,752 778,770 760,778 747,790 746,812 752,836 766,850 790,858 810,862 814,890 830,908 848,918 862,914 874,917',e1=True)
coast('zazalda-south','972,1064 956,1066 944,1074 939,1088 944,1102 956,1109 969,1109',True,True)
coast('zazalda-south','1240,1205 1256,1206 1276,1207 1292,1200 1302,1186 1296,1170 1280,1160 1264,1150 1256,1136 1262,1120 1271,1104 1274,1090 1270,1080',True,True)
coast('zazalda-east','1516,1080 1517,1094 1532,1110 1545,1127 1554,1118 1566,1094 1580,1080 1584,1060 1582,1044 1592,1020 1612,1004 1616,988 1612,974 1632,956 1640,940 1652,920 1661,900 1661,880 1654,862 1640,850 1620,848 1604,845 1592,844',True,True)
coast('zazalda-east','1624,757 1640,754 1654,738 1662,726 1684,716 1704,706 1716,690 1730,668 1748,652 1772,640 1784,630 1774,610 1766,596 1764,578 1744,568 1732,548 1716,532 1708,510 1706,484 1698,462 1674,462 1656,448 1638,428 1632,414 1642,396 1632,376 1620,356',True)
coast('zazalda-west','917,808 914,794 906,784 900,778',True)
coast('zazalda-west','971,840 974,828 982,814 994,806 1006,812 1013,828 1014,848 1010,864 1013,872',True,True)
coast('zazalda-west','1099,840 1104,826 1118,814 1132,808 1150,810 1162,816 1172,832 1184,842 1198,852 1204,862 1205,872',True,True)
coast('zazalda-east','1259,872 1262,856 1272,846 1284,842 1294,852 1300,866 1299,874',True,True)
coast('zazalda-east','1353,820 1338,814 1328,798 1330,784 1337,768',True)
for s in ['1970,1240 1950,1200 1924,1186 1906,1162 1894,1138 1884,1116 1864,1112 1846,1096 1830,1086 1804,1084 1778,1078 1773,1094 1772,1112 1764,1130 1744,1140 1736,1152 1742,1170 1748,1200 1748,1224 1734,1248 1712,1266 1696,1264 1680,1278 1676,1306 1662,1330 1630,1330 1618,1352 1630,1370 1634,1400 1632,1418 1612,1434 1594,1450 1582,1468 1560,1464 1540,1460 1518,1474 1496,1486 1470,1488 1446,1478 1432,1458 1418,1458 1406,1474 1402,1494 1384,1514 1364,1524 1346,1528 1352,1550 1370,1566 1386,1580 1393,1606 1392,1636 1414,1654 1434,1672 1452,1686 1470,1684 1490,1671 1508,1670 1526,1682 1536,1700 1534,1720 1520,1742 1500,1754 1486,1766 1490,1790 1486,1820 1470,1844 1450,1860 1432,1880 1400,1896 1372,1903 1340,1892 1310,1876 1294,1854 1280,1846 1260,1851 1236,1842 1214,1838 1200,1858 1170,1874 1144,1890 1116,1908 1090,1916 1068,1912 1046,1906 1028,1924 1014,1933 984,1937 952,1940 926,1934 904,1928 898,1946 880,1954 868,1946 856,1926 836,1918 816,1912 802,1888 786,1870 770,1882 744,1870 722,1852 714,1856 712,1880 704,1896 706,1908 720,1918 726,1934 738,1950 744,1968','516,1524 502,1534 490,1542 490,1572 474,1596 470,1616 454,1640 446,1662 424,1680 400,1690 398,1698 412,1718 424,1744 444,1751 472,1754 486,1772 498,1790 512,1807 544,1807 572,1802 604,1806 628,1808 646,1820 656,1844 668,1858 684,1871 694,1858 700,1836 710,1812 716,1790 734,1766 724,1746 714,1724 704,1730 690,1732 672,1724 660,1704 660,1686 664,1672 652,1660 632,1654 618,1642 604,1616 598,1594 586,1576 574,1560 568,1541 548,1543 532,1538 516,1524','88,1652 102,1664 124,1668 140,1658 164,1662 196,1670 224,1682 252,1690 268,1691 240,1698 216,1706 196,1710 188,1703 176,1714 148,1722 112,1728 88,1722']: wl('far-land',P(s))
try:
    exec(open('scratch/extra.py').read())
except FileNotFoundError: pass
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
# floors first in each group
o=head
for k,name in AR:
    e=sorted(els[k],key=lambda s:0 if 'id="floor' in s else 1)
    o+=f'<g id="{k}" data-name="{name}">\n'+'\n'.join(e)+'\n</g>\n'
open('out/drawing.svg','w').write(o+'</svg>\n'); print(n)
