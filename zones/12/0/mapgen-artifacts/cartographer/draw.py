import json,re
from shapely.geometry import shape,Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union,linemerge
g=json.load(open('walkable.geojson'))
w=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
w=w.buffer(2,join_style=2).buffer(-2,join_style=2)
w=w.buffer(-2.5,join_style=2).buffer(2.5,join_style=2)
w=w.buffer(3).buffer(-6).buffer(3)
def geoms(x): return [p for p in (x.geoms if hasattr(x,'geoms') else [x]) if p.geom_type=='Polygon' and p.area>4]
w=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>1000]) for p in geoms(w)])
P=lambda s:[tuple(map(float,q.split(','))) for q in s.split()]
R=lambda s,h=6:LineString(P(s)).buffer(h,cap_style=2,join_style=2)
G=lambda s:Polygon(P(s))
def hall(x,y):
  a=[(-6,-27),(6,-27),(19,-19),(27,-6),(27,6),(19,19),(6,27),(-6,27),(-19,19),(-27,6),(-27,-6),(-19,-19)]
  return Polygon([(x+i,y+j) for i,j in a])
def ringC(dy):  # broken ring round a rock pillar, centre 1024,736+dy
  o=G("992,730 992,726 998,722 1021,717 1023,726 1012,729 1012,738 1017,743 1024,746 1030,745 1038,739 1040,735 1034,731 1041,721 1049,728 1050,730 1050,742 1042,751 1030,758 1020,758 1010,754 999,744 997,742 992,742")
  from shapely.affinity import translate
  return translate(o,0,dy)
def octa(x,y,r=10):
  k=4
  return Polygon([(x-k,y-r),(x+k,y-r),(x+r,y-k),(x+r,y+k),(x+k,y+r),(x-k,y+r),(x-r,y+k),(x-r,y-k)])
pillars=[octa(832,736),octa(1152,928)]
voids=[G("1140,858 1150,857 1161,867 1150,878 1146,877 1140,868"),G("1084,1367 1091,1365 1102,1376 1101,1382 1091,1388 1081,1387 1080,1381 1084,1379")]
built=[
 # south-west cavern
 R("456,1376 572,1376"),R("512,1376 512,1338 516,1328 523,1318"),
 G("506,1382 518,1382 518,1384 538,1384 538,1394 534,1402 525,1406 490,1406 484,1394 484,1384 506,1384"),
 # south hall
 hall(768,1312),R("742,1312 728,1312 714,1319 704,1336 704,1358 698,1367"),R("768,1338 768,1357"),R("794,1312 828,1312"),R("768,1287 768,1250"),
 R("706,1241 716,1247 724,1248 827,1248"),G("742,1242 742,1231 746,1220 760,1224 771,1219 790,1219 792,1242"),
 # north-west hall
 hall(704,864),R("633,806 640,814 640,838"),R("640,836 640,850",3),G("630,848 650,848 656,856 656,872 650,878 630,878 624,872 624,856"),R("654,864 678,864",5),
 R("704,838 704,800"),R("676,800 752,800"),G("684,796 684,783 690,778 700,778 702,781 716,782 716,796"),
 R("704,890 703,904 696,917 684,926 661,929"),R("730,864 743,864 757,870 766,881 769,897 769,912"),
 # north rings
 R("769,747 776,739 786,736 815,736"),G("828,714 838,715 846,724 850,730 852,730 852,752 838,752 838,767 827,767 827,759 815,750 811,742 811,730 818,719"),R("850,736 890,736"),
 R("966,736 1000,736"),ringC(0),R("1049,736 1068,736 1079,742"),
 # east cavern, north
 R("1146,806 1152,814 1152,850"),G("1146,844 1158,844 1160,851 1170,859 1170,872 1163,877 1158,884 1158,890 1146,890 1134,878 1130,864 1133,846"),
 R("1168,864 1249,864"),R("1248,864 1259,863 1268,857 1275,847 1279,834 1282,816 1290,806"),
 R("1152,886 1152,914"),G("1146,912 1136,916 1124,923 1124,933 1133,934 1145,945 1146,950 1156,950 1164,946 1172,934 1172,922 1168,913 1158,909"),
 R("1168,928 1245,928"),G("1194,924 1194,906 1222,906 1229,909 1229,924"),
 R("1216,930 1216,967 1220,980 1232,990 1254,993 1270,1001 1279,1016 1280,1031"),
 hall(1280,1056),R("1280,1081 1280,1094 1273,1108 1262,1117 1249,1120"),R("1255,1056 1240,1056 1227,1048 1217,1033 1216,1015 1207,1001 1192,992 1172,992"),
 G("1130,976 1140,968 1157,982 1170,973 1174,986 1184,986 1184,998 1178,998 1164,1004 1159,1012 1147,1012 1148,1000 1138,988"),
 R("1153,1006 1152,1030 1146,1046 1134,1055 1126,1056 1094,1056"),
 R("1305,1056 1326,1056"),G("1324,1050 1336,1052 1357,1033 1367,1045 1354,1060 1361,1072 1350,1079 1338,1079 1332,1067 1324,1062"),R("1344,1076 1344,1094"),R("1344,1093 1344,1108",3),
 G("1334,1106 1352,1106 1360,1114 1360,1130 1352,1136 1334,1136 1328,1130 1328,1114"),R("1358,1120 1372,1120",4),R("1370,1120 1384,1120 1394,1125 1402,1133"),
 # centre, wooden decks
 G("890,998 902,998 902,1040 912,1040 912,1024 954,1024 954,1034 976,1034 976,1044 958,1044 958,1049 960,1049 960,1065 944,1065 944,1049 950,1049 950,1044 938,1044 938,1034 925,1034 925,1046 890,1046 890,1066 902,1066 902,1062 915,1062 915,1077 976,1076 980,1070 980,1050 1020,1050 1020,1062 989,1062 989,1076 984,1084 976,1088 950,1088 950,1094 989,1094 989,1114 1020,1114 1020,1126 976,1126 976,1107 938,1107 938,1088 915,1088 915,1097 918,1097 918,1110 912,1110 912,1123 925,1123 925,1132 944,1132 944,1117 970,1117 970,1130 966,1130 966,1180 954,1180 954,1146 890,1146 890,1123 899,1123 899,1110 877,1110 877,1126 839,1126 839,1114 870,1114 870,1098 902,1098 902,1075 877,1075 877,1046 874,1046 874,1034 890,1034"),
 R("832,998 832,1018"),
 R("1030,1248 1066,1248 1076,1251 1084,1259"),
 # east walkway and its platforms
 R("1095,1120 1251,1120"),G("1210,1116 1210,1112 1190,1112 1190,1099 1198,1092 1238,1092 1243,1097 1243,1112 1222,1112 1222,1116"),
 R("1216,1124 1216,1224 1211,1233 1203,1241"),G("1218,1166 1238,1166 1238,1190 1234,1196 1218,1196"),R("1188,1184 1212,1184"),
 # far east
 R("1473,1133 1481,1124 1491,1120 1596,1120"),G("1544,1116 1544,1089 1538,1089 1538,1079 1544,1078 1544,1071 1557,1071 1560,1081 1556,1090 1556,1116"),
 G("1544,1124 1544,1142 1538,1152 1538,1162 1550,1166 1550,1171 1556,1171 1560,1157 1554,1150 1556,1124"),
 # south rings
 R("899,1368 909,1376 1000,1376"),ringC(640),R("1049,1376 1064,1376"),R("1088,1318 1088,1348"),
 G("1082,1344 1094,1344 1100,1360 1108,1370 1112,1370 1112,1382 1102,1394 1091,1398 1078,1397 1072,1390 1070,1382 1062,1382 1062,1370 1070,1368 1082,1355"),R("1108,1376 1132,1376 1142,1373 1150,1365"),
]
# connecting slot of the 1190 platform: 1112..1114 stays open only at the stair
B=unary_union(built)
tunnels=[box(288,1300,458,1392),box(518,1281,592,1328),box(570,1358,712,1392),box(632,1150,718,1256),box(826,1178,1034,1260),box(1074,1240,1102,1320),box(1140,1230,1213,1386),
 box(826,1300,912,1384),box(760,1356,842,1408),box(566,788,650,813),box(630,918,663,1024),box(750,740,781,810),box(760,908,906,1000),box(888,726,968,746),box(1074,736,1160,813),box(1018,1046,1096,1066),box(1018,1108,1096,1130),
 box(670,1045,841,1130),box(1390,1112,1484,1192),box(1594,1108,1723,1132)]
T=unary_union([w.intersection(b) for b in tunnels])
ce=R("1282,814 1296,802 1320,801 1333,795 1341,786 1344,772 1344,757 1349,744",6.5)
T=T.union(ce.difference(box(1325,700,1400,788))) .union(R("832,1398 831,1415 823,1431 809,1438 800,1438",6.5))
ctx={ 'z0c0':G("568,794 552,793 532,794 532,806 552,807 568,805"),'z0c2':R("640,1022 640,1034 634,1045 622,1054 606,1056"),
 'z0c8':G("570,1281 571,1262 569,1246 582,1246 583,1262 582,1281"),'z0cc':G("1720,1114 1732,1118 1745,1117 1756,1116 1756,1127 1738,1129 1720,1125"),'z0ce':ce.intersection(box(1325,700,1400,788))}
halves={'z0c4':(w.intersection(box(724,1060,762,1130)),box(761,1000,3000,1300)),'z0c6':(w.intersection(box(636,1160,675,1192)),None),'z0ca':(w.intersection(box(380,1360,417,1390)),None),'z0c0':(None,None)}
for k,(c,_) in halves.items():
  if c is not None: ctx[k]=c
out_main=[box(660,1040,761,1132),box(630,1140,674,1196),box(280,1290,416,1392),box(500,780,568,812),box(620,1022,650,1060),box(560,1200,590,1281),box(1720,1100,1800,1140),box(1325,700,1400,788)]
F=B.union(T).difference(unary_union(out_main+voids+pillars))
F=unary_union([p for p in geoms(F)])
F=F.buffer(.6,join_style=2).buffer(-.6,join_style=2)
seams=[(776,739),(711,1244),(905,1374),(1207,1237),(1146,1369),(1398,1129),(1477,1128),(1080,1255),(1149,810),(637,811),(700,1364),(1287,810),(458,1377),(838,1120),(897,1000)]
D=unary_union([Point(p).buffer(11) for p in seams])
sm=F.buffer(-3.5).buffer(7).buffer(-3.5)
F=F.difference(D).union(sm.intersection(D)).buffer(.3,join_style=2).buffer(-.3,join_style=2)
def rnd(poly,tol=1.1):
  poly=poly.simplify(tol)
  f=lambda r:[(round(x),round(y)) for x,y in r.coords]
  p=Polygon(f(poly.exterior),[f(r) for r in poly.interiors if Polygon(r).area>25])
  return p.buffer(0) if not p.is_valid else p
F=unary_union([rnd(p) for p in geoms(F)])
Tz=T.difference(B.buffer(.3)).buffer(.5)
Tf=unary_union([p for p in geoms(Tz)])
C={k:unary_union([rnd(p) for p in geoms(v)]) for k,v in ctx.items()}
areas=[("newton-south-west",box(0,1270,600,2048)),("newton-north-west",box(0,0,790,1030)),("newton-south-hall",box(0,1030,906,2048).difference(box(761,1030,906,1178))),("newton-north-rings",box(790,0,1118,860)),
 ("newton-centre",box(761,860,1057,1240)),("newton-south-rings",box(860,1178,1180,2048)),("newton-far-east",box(1398,0,2048,2048)),("newton-east",box(0,0,2048,2048))]
rest=box(0,0,2048,2048);AR=[]
for n,b in areas: AR.append((n,b.intersection(rest)));rest=rest.difference(b)
def area(pt):
  for n,b in AR:
    if b.buffer(.01).contains(Point(pt)): return n
grp={n:[] for n,_ in areas}
def ringd(r): 
  c=[(round(x),round(y)) for x,y in r.coords];c=[c[0]]+[b for a,b in zip(c,c[1:]) if a!=b]
  c=list(LineString(c).simplify(0).coords) if len(c)>4 else c;c=[(round(x),round(y)) for x,y in c]; return 'M'+' L'.join(f'{x},{y}' for x,y in c[:-1])+' Z'
cnt={'floor':0,'wall':0,'ledge':0}
def nid(k): cnt[k]+=1; return f'{k}-{cnt[k]}'
def fl(poly,cls,layer,ar=None):
  for p in geoms(poly):
    if p.area<14: continue
    d=' '.join([ringd(p.exterior)]+[ringd(r) for r in p.interiors])
    a=ar or area(p.representative_point())
    grp[a].append(f'<path id="{nid("floor")}" class="{cls}" fill-rule="evenodd" data-layer="{layer}" d="{d}"/>')
def wl(c,cls,layer='walls',extra='',kind='wall',a=None):
  closed=c[0]==c[-1] and len(c)>3
  cc=c[:-1] if closed else c
  d='M'+' L'.join(f'{round(x)},{round(y)}' for x,y in cc)+(' Z' if closed else '')
  m=LineString(c).interpolate(.5,normalized=True)
  grp[a or area(m)].append(f'<path id="{nid(kind)}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
# floors: one piece per area and ground
nat=F.intersection(Tf)
for n,b in AR:
  fl(F.difference(Tf).intersection(b),'rm-f-floor_built','floor-L0',n)
  fl(nat.intersection(b),'rm-f-floor_field','floor-L0',n)
for k,c in C.items(): fl(c,'rm-f-floor_field','context')
# walls: the floor's edge, open at the exits, split where the ground changes
op=unary_union(list(C.values())).buffer(1.6).union(box(566,1279.4,586,1282.6)).union(box(1328,786.4,1354,789.6)).union(box(798,1425,801.5,1450))
def edges(r):
  c=[(round(x),round(y)) for x,y in r.coords]
  return list(zip(c,c[1:]))
holesdone=[]
for p in geoms(F):
  for r in [p.exterior]+list(p.interiors):
    rp=Polygon(r)
    if r is not p.exterior and rp.area<700:
      vo=any(rp.intersects(v) and rp.intersection(v).area>.5*v.area for v in voids)
      pi=any(rp.intersection(v).area>.5*v.area for v in pillars)
      print('small hole',rp.bounds,rp.area,vo,pi)
      if vo: wl(list(r.coords),'rm-s-wall_built',extra=' data-pit="1"');continue
      wl(list(r.coords),'rm-s-wall' if pi else 'rm-s-wall_built');continue
    es=[]
    for a,b in edges(r):
      m=((a[0]+b[0])/2,(a[1]+b[1])/2)
      if op.contains(LineString([a,b])): es.append((a,b,None));continue
      cls='rm-s-wall' if Tf.buffer(1.2).contains(Point(m)) else 'rm-s-wall_built'
      es.append((a,b,(cls,area(m))))
    # rotate to a change
    n=len(es);s=next((i for i in range(n) if es[i][2]!=es[i-1][2]),0)
    es=es[s:]+es[:s];cur=None
    runs=[]
    for a,b,k in es:
      if runs and runs[-1][0]==k: runs[-1][1].append(b)
      else: runs.append([k,[a,b]])
    for k,c in runs:
      if k: wl(c,k[0],a=k[1])
def led(s): 
  c=P(s);wl(c,'rm-s-wall_built',kind='ledge')
for s in ["1248,858 1248,870","1210,1153 1222,1153","877,1046 890,1046","912,1123 912,1146","742,1242 762,1242","774,1242 792,1242"]: led(s)
# the pillars of the broken rings, closed on their open side
for dy in (0,640): wl([(1023,726+dy),(1029,725+dy),(1034,731+dy)],'rm-s-wall')
# caverns: from the game map, no floor; ends on the walkways' edges
E=F.union(unary_union(list(C.values())))
exec(open('scratch/caves.py').read())
for s in caves:
  l=LineString(P(s)).difference(E.buffer(.2))
  ls=[x for x in (l.geoms if hasattr(l,'geoms') else [l]) if x.length>8]
  for x in ls:
    c=list(x.coords)
    for i in (0,-1):
      q=Point(c[i]);d=q.distance(E)
      if 1<d<14:
        n=E.boundary.interpolate(E.boundary.project(q));t=(n.x,n.y)
        c=[t]+c if i==0 else c+[t]
    x=LineString(c)
    wl(list(x.coords),'rm-s-wall',extra=' data-unreached="1"')
src=open('drawing.svg').read()
head=src[:src.index('</defs>')+7]
names={n:n.replace('newton-','').replace('-',' ').capitalize() for n,_ in areas}
s=head+'\n'+'\n'.join(f'<g id="{n[7:]}" data-name="{names[n]}">\n'+'\n'.join(v)+'\n</g>' for n,v in grp.items() if v)+'\n</svg>\n'
open('out/drawing.svg','w').write(s);print(cnt)
