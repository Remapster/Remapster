import json,sys
sys.path.insert(0,'scratch')
from shapely.geometry import shape,Polygon,box,Point,LineString
from shapely.ops import unary_union as U
import rasterize as R
P=R.P;rm,rl,om,ol=R.rockm,R.rockl,R.oram,R.oral
polys=lambda g:[q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>0]
at=lambda g,x,y:min(polys(g),key=lambda q:q.distance(Point(x,y)))
big=lambda g:max(polys(g),key=lambda q:q.area)
fill=lambda g:U([Polygon(q.exterior) for q in polys(g)])
PL=lambda t:Polygon([tuple(map(float,q.split(','))) for q in t.split()]).buffer(0)
sm=lambda g,o=1.5,c=1.5:g.buffer(c).buffer(-c-o).buffer(o)
def rnd(g,t=1.0,hole=30):
    f=lambda r:[(round(a),round(b)) for a,b in r.coords]
    g=g.simplify(t)
    return U([Polygon(f(q.exterior),[f(i) for i in q.interiors if Polygon(i).area>hole]).buffer(0) for q in polys(g) if q.area>20])
B=lambda x0,y0,x1,y1:box(x0,y0,x1,y1)
CW=B(704,700,768,1217);CE=B(896,960,1408,1024)

def hall(rock,ora,b,lobes,seeds):
    r=rock.intersection(b);pools=U([at(ora,*q) for q in seeds])
    g=big(U([r,pools.buffer(.8)]).difference(U(lobes)))
    return Polygon(big(sm(g)).exterior),fill(fill(pools.intersection(g)).buffer(3.5).buffer(-4.5).buffer(1))
g7r=U([rl.intersection(B(768,846,958,936)),rm.intersection(B(768,934,896,1026)).difference(B(880,934,896,970))])
g7,g7p=hall(g7r,ol,B(768,846,958,1026),[B(768,972,804,1012),B(861,970,896,1007)],[(845,883),(850,935),(819,940),(812,990),(848,990)])
isl0=[sm(PL('848,922 852,914 862,910 869,916 868,925 862,928 866,936 850,938 848,930'),.1,.1)]  # rock in the big pool
CP=PL('845,905 849,901 856,902 867,905 874,912 874,919 867,927 861,924 867,919 867,914 861,911 856,914 854,921 849,927 850,934 856,936 866,934 866,939 855,941 843,938 838,931 838,921 848,914 844,909')
i7,i7p=hall(rm,om,B(1050,832,1200,960),[B(1090,830,1138,867),B(1100,926,1140,962)],[(1113,880),(1118,912)])
h9,h9p=hall(rm,om,B(916,1089,1056,1220),[B(970,1088,1012,1123),B(976,1181,1014,1220)],[(984,1135),(992,1167)])
h6=Polygon(big(U([rm.intersection(B(990,730,1130,860)),B(1039,783,1077,796).intersection(rm.buffer(6))]).buffer(2).buffer(-2)).exterior)
h6p=fill(sm(at(om,1044,755),1,1))
e10=fill(rm.intersection(B(640,1200,704,1275)));e10p=sm(at(om,674,1240),1,1)
i10=fill(rm.intersection(B(1152,1200,1210,1275)));i10p=sm(at(om,1186,1246),1,1)
tun=rl.intersection(B(1220,1023,1285,1150)).difference(ol).buffer(.4)
loW=U([PL('713,816 713,826 711,842 706,853 705,862 706,873 704,874 704,886 709,886 711,895 711,905 706,920 706,936 712,944 716,950 718,962 714,973 721,962 720,953 715,935 716,932 739,932 740,938 746,962 744,980 742,1000 746,984 752,964 752,956 749,942 747,931 747,925 749,912 752,897 752,888 748,876 746,870 754,867 769,872 769,855 760,855 750,848 752,832 752,822 747,816 743,816 746,835 743,852 738,862 738,870 742,882 746,892 746,897 742,910 739,925 716,925 714,922 719,903 719,892 715,877 712,867 713,857 717,842 719,832 719,823 716,816'),
 PL('713,1007 713,1018 714,1026 711,1032 703,1031 703,1044 708,1045 706,1058 710,1077 713,1087 711,1097 712,1106 714,1105 719,1091 719,1085 714,1069 716,1060 739,1060 742,1067 746,1085 746,1092 743,1103 743,1112 747,1103 752,1092 752,1086 747,1070 747,1065 756,1065 769,1064 769,1050 762,1050 752,1055 746,1055 745,1044 741,1048 738,1053 716,1053 714,1050 719,1026 719,1019 716,1010')])
loE=U([PL('1047,958 1065,958 1062,970 1065,981 1073,980 1085,975 1096,976 1100,977 1100,984 1096,983 1085,982 1070,987 1059,989 1059,1013 1062,1015 1085,1008 1091,1008 1104,1013 1107,1016 1095,1016 1085,1015 1069,1018 1057,1023 1044,1020 1041,1026 1031,1026 1033,1016 1007,1016 1010,1012 1020,1008 1027,1008 1034,1010 1049,1015 1053,1013 1053,989 1040,985 1040,981 1055,982'),
 PL('1239,958 1257,958 1254,970 1257,981 1265,980 1277,975 1284,975 1296,980 1303,985 1296,985 1277,982 1262,987 1251,989 1251,1013 1254,1015 1277,1008 1284,1008 1296,1013 1299,1016 1272,1016 1273,1026 1263,1026 1260,1020 1249,1023 1236,1020 1222,1016 1206,1017 1198,1014 1206,1010 1214,1008 1221,1008 1241,1015 1245,1013 1245,989 1232,985 1232,981 1247,982')])
rest=rm.difference(U([B(1085,830,1140,867),B(1100,926,1140,962),B(970,1088,1012,1123),B(976,1181,1014,1220),CW.buffer(-.5),CE.buffer(-.5),B(1279,1080,1540,1480),B(768,930,896,1026),B(768,770,926,873),B(1230,1020,1282,1047.5),B(1226,1129.5,1264,1146)]))
hiBoxes=B(585,780,705,866).difference(B(655,858,705,870))
loops=[q for q in polys(rest.buffer(.5)) if q.centroid.y<850 and q.centroid.x<703]
rlo=[];rhi=[]
for q in polys(rest.buffer(.4)):
    if q.area<150 or B(1246,1186,1281,1310).contains(q): continue
    c=q.representative_point(); b=q.bounds
    if b[0]<700 and b[1]<800: continue                      # west loop: upper west
    if b[0]>=1090 and b[1]>=1020 and b[3]>1030 and b[0]>1085: rhi.append(q)
    else: rlo.append(q)
print([[round(v) for v in q.bounds] for q in rlo],'HI',[[round(v) for v in q.bounds] for q in rhi])
loop=max(loops,key=lambda q:q.area)
ctxK=U([loop.intersection(B(590,835,622,875)),loop.intersection(B(600,853,668,875))])
loop=loop.difference(U([B(590,835,622,875),B(600,853,668,875)]))
upW=U([PL('711,787 706,791 706,798 708,806 710,816 712,826 711,842 702,842 702,853 713,856 717,842 719,832 719,823 718,815 715,808 715,803 738,803 741,812 745,820 746,835 743,845 743,856 747,848 752,832 752,822 748,812 748,807 756,806 770,809 770,790 758,794 751,797 747,793 742,788 739,797 715,797 712,793')])
tunU=PL('768,791 776,791 787,799 801,815 808,826 810,841 814,850 825,854 852,855 852,871 837,872 828,872 816,868 806,861 800,852 791,835 789,822 784,815 777,811 768,809')
cut=PL('814,859 700,973 700,700 973,700')
ctxI=tunU.difference(cut); tunU=tunU.intersection(cut)
upWest=sm(U([upW,big(loop),tunU]).buffer(.5).buffer(-.5),.6,.6)
low=sm(U([g7,i7,h9,h6,e10,tun,loW,loE]+rlo).buffer(.6).buffer(-.6),.9,.8)
ctxM=low.intersection(B(460,1100,511,1200)); low=low.difference(B(460,1100,511,1200))
ctxs=[ctxM]
slope=PL('1096,976 1103,979 1119,982 1132,985 1141,988 1160,993 1185,1008 1194,1010 1206,1009 1218,1009 1233,1013 1230,1016 1207,1017 1207,1026 1190,1026 1191,1020 1181,1012 1160,1001 1150,1000 1139,995 1122,991 1096,983')
p4=fill(P[4].intersection(B(1279,1131,1474,1341)));p4=big(p4.buffer(-3).buffer(3))
k9=U([rm.intersection(B(1279,1080,1473,1134)).difference(om).difference(B(1332,1115,1345,1125)),PL('1346,1100 1349,1112 1355,1122 1365,1133 1366,1142 1380,1142 1380,1100')])
boss=rm.intersection(B(1278,1339,1474,1480));bossp=[q for q in (Polygon(i) for i in big(boss).interiors) if q.area>60]
hi=sm(U([slope,p4,k9,Polygon(big(boss).exterior),i10]+rhi).buffer(.6).buffer(-.6),.9,.8)
hi=big(hi)
for n in('low','hi','upWest'):print(n,[(round(q.area),[round(v) for v in q.bounds]) for q in polys(globals()[n])])
LOW,HI,UW=[rnd(U([q for q in polys(g) if q.area>150]),1.0,1e4) for g in(low,hi,upWest)]
# passages and the ways past exits
def snap(g,x,y0,y1):
    f=lambda r:[(x if abs(a-x)<=2.5 and y0<b<y1 else a,b) for a,b in r.coords]
    return U([Polygon(f(q.exterior),[f(i) for i in q.interiors]).buffer(0) for q in polys(g)])
LOW=snap(snap(LOW,704,1230,1265),1408,780,820);HI=snap(snap(HI,1152,1230,1266),1472,1100,1140)
cx={'M':rnd(ctxM),'K':rnd(ctxK),'I':rnd(big(PL('800,848 812,848 822,850 852,850 852,870 800,870').difference(cut).difference(LOW.buffer(3.5)))).difference(UW)}
def rim(g,x):  # the floor's two corners on a vertical cut
    ys=[round(b) for q in polys(g) for a,b in q.exterior.coords if abs(a-x)<=2.5];return min(ys),max(ys)
r=rim(LOW.intersection(B(700,1220,710,1270)),704);print('e10',r);cx['E10']=box(704,r[0],740,r[1])
r=rim(HI.intersection(B(1150,1230,1156,1264)),1152);print('i10',r);cx['I10']=box(1116,r[0],1152,r[1])
r=rim(LOW.intersection(B(1400,780,1412,820)),1408);print('k6',r);cx['K6']=box(1408,r[0],1444,r[1])
r=rim(HI.intersection(B(1468,1100,1476,1140)),1472);print('k9',r);cx['K9']=box(1472,r[0],1508,r[1])
# canyons, pools, cavern
def region(seeds,b,fl):
    s=U([at(o.intersection(b),*q) for o in(om,ol) for q in seeds]+[fl.intersection(b)])
    return Polygon(big(s.buffer(2.5).buffer(-4).buffer(1.5)).exterior)
ALL=U([LOW,HI,UW])
rw=region([(730,740),(730,850),(730,990),(730,1120)],CW,U([loW,upW]));re=region([(950,992),(1150,990),(1220,998),(1300,996)],CE,U([loE,slope]))
cav=PL('1318,1126 1321,1132 1324,1144 1323,1157 1318,1165 1306,1170 1301,1176 1301,1187 1293,1192 1283,1195 1270,1195 1262,1201 1259,1212 1258,1232 1258,1246 1250,1258 1252,1267 1257,1276 1258,1290 1266,1299 1285,1300 1305,1301 1314,1307 1325,1311 1333,1307 1346,1306 1353,1299 1376,1299 1400,1299 1404,1302 1425,1304 1440,1307 1453,1311 1470,1301 1483,1298 1493,1287 1492,1268 1493,1252 1498,1247 1500,1236 1493,1228 1492,1216 1487,1205 1477,1194 1463,1193 1451,1187 1450,1180 1442,1173 1434,1165 1428,1155 1430,1145 1427,1132 1430,1126 1430,1100 1318,1100')
pil=[PL(t) for t in ('1293,1248 1299,1240 1310,1236 1322,1237 1334,1244 1339,1255 1336,1268 1337,1275 1323,1285 1313,1285 1300,1277 1293,1270 1295,1258',
'1341,1190 1340,1178 1346,1169 1357,1166 1372,1171 1379,1183 1379,1192 1374,1199 1360,1210 1348,1207 1341,1195','1303,1210 1310,1200 1326,1198 1338,1212 1332,1226 1312,1229 1303,1218',
'1272,1213 1281,1209 1293,1208 1293,1226 1286,1235 1275,1234 1271,1224','1326,1143 1333,1137 1345,1143 1346,1152 1340,1160 1328,1156','1391,1153 1400,1143 1416,1141 1424,1153 1419,1170 1404,1174 1393,1163',
'1410,1212 1420,1189 1437,1185 1454,1194 1457,1210 1450,1227 1428,1233 1414,1224','1457,1227 1466,1215 1475,1222 1476,1233 1467,1240 1459,1236','1399,1250 1410,1239 1419,1254 1410,1264 1402,1258',
'1441,1263 1452,1251 1468,1254 1475,1270 1460,1286 1445,1279 1441,1270')]
pil=[rnd(q) for q in U(pil).geoms]; pil=[q.difference(HI.buffer(5)) for q in pil]
cav=rnd(cav).difference(HI).difference(U(pil))
F=ALL
pits=[]
for g,nm in((rw,'canyon-w'),(re,'canyon-e')):
    d=rnd(g).difference(F)
    for q in polys(d):
        q=max(polys(q.buffer(-1.2).buffer(1.2,join_style=2)),key=lambda z:z.area,default=None)
        if q is not None and q.area>90: pits.append((nm,q))
for q in polys(cav):
    if q.area>200: pits.append(('cavern',q))
wt=U([LOW,HI])
for g in polys(U([g7p.difference(CP.convex_hull.buffer(3)),CP,i7p,h9p,h6p,e10p,i10p]+[sm(q,1,1) for q in bossp])):
    if g.area>40: pits.append(('pool',rnd(g,1.2).intersection(wt)))
pits=[(n,q) for n,g in pits for q in polys(g) if q.area>35]
ir=lambda q:Polygon([(round(a),round(b)) for a,b in q.exterior.coords],[[(round(a),round(b)) for a,b in i.coords] for i in q.interiors]).buffer(0)
pits=[(n,big(ir(q))) for n,q in pits]
PIT=U([q for _,q in pits])
for n,q in pits: print('pit',n,round(q.area),[round(v) for v in q.bounds],len(q.interiors))
LOWf,HIf,UWf=[g.difference(U([q for n,q in pits if n=='pool'])) for g in(LOW,HI,UW)]
from shapely.ops import linemerge
def lines(g): return [l for l in getattr(g,'geoms',[g]) if l.geom_type=='LineString' and not l.is_empty]
def mg(g):
    ls=lines(g)
    return [] if not ls else lines(linemerge(ls))
CX=U(list(cx.values()))
def walls(f,opens):
    w=f.boundary.difference(PIT.boundary.buffer(1.3)).difference(U(opens+[CX.boundary.buffer(1.2)] ))
    return [l for l in mg(w) if l.length>5]
seam=box(1094.5,977,1101,983)
o1=[seam]
WL=walls(LOWf,o1);WH=walls(HIf,o1);WU=walls(UWf,[])
UP=U([HI,UW]);UB=UP.boundary.buffer(2.6)
vis=[];hid=[]
for l in WL:
    vis+= [q for q in mg(l.difference(UP.buffer(-.3))) if q.length>4]
    hid+= [q for q in mg(l.intersection(UP).difference(UB)) if q.length>14]
# ---- write
S='http://www.w3.org/2000/svg'
def d(q): return ' '.join('M'+' L'.join(f'{round(a)},{round(b)}' for a,b in r.coords[:-1])+' Z' for r in[q.exterior,*q.interiors])
def dl(l):
    p=[(round(a),round(b)) for a,b in l.simplify(.7).coords];p=[(1096,976) if abs(a-1096)<6 and abs(b-976)<4 and k in(0,len(p)-1) else (a,b) for k,(a,b) in enumerate(p)];p=[p[0]]+[b for a,b in zip(p,p[1:]) if a!=b];return p
G={};n=[0,0]
def fl(area,g,lay,ex=''):
    for q in polys(g):
        if q.area<30: continue
        n[0]+=1;G.setdefault(area,[]).append(f'<path id="floor-{n[0]}" data-layer="{lay}" class="rm-f-floor_field"{ex} d="{d(q)}"/>')
def wl(area,ls,lay='walls'):
    for l in ls:
        p=dl(l)
        if len(p)<2: continue
        n[1]+=1; cl=p[0]==p[-1] and len(p)>3
        G.setdefault(area,[]).append(f'<path id="wall-{n[1]}" data-layer="{lay}" class="rm-s-wall" d="M'+' L'.join(f'{a},{b}' for a,b in(p[:-1] if cl else p))+(' Z' if cl else '')+'"/>')
fl('lower-caves',LOWf,'floor-L0')
fl('high-tunnel',UWf,'floor-L1');fl('upper-caves',HIf,'floor-L1')
for k,g in cx.items(): fl({'M':'lower-caves','E10':'lower-caves','K6':'lower-caves','K':'high-tunnel','I':'high-tunnel'}.get(k,'upper-caves'),g,'context')
wl('lower-caves',vis);wl('lower-caves',hid,'walls-hidden');wl('high-tunnel',WU);wl('upper-caves',WH)
an={'canyon-w':'west-canyon','canyon-e':'east-canyon','cavern':'lava-cavern','pool':'lava-pools'}
for nm,q in pits:
    n[1]+=1;G.setdefault(an[nm],[]).append(f'<path id="wall-{n[1]}" data-layer="walls" class="rm-s-wall" data-pit="1" d="{d(q)}"/>')
# door frames: a built stub on each side, the opening 10 px
def door(area,x,y,ver,fl_):
    f=fl_
    L=LineString([(x,y-14),(x,y+14)] if ver else [(x-14,y),(x+14,y)]).intersection(f)
    L=min(lines(L),key=lambda l:l.distance(Point(x,y)))
    (a,b),(c,e)=L.coords[0],L.coords[-1]; print('door',x,y,'way',round(L.length,1))
    for s in (((x,round(b)),(x,y-5)),((x,y+5),(x,round(e)))) if ver else (((round(a),y),(x-5,y)),((x+5,y),(round(c),y))):
        if abs(s[0][0]-s[1][0])+abs(s[0][1]-s[1][1])<2: continue
        n[1]+=1;G[area].append(f'<path id="wall-{n[1]}" data-layer="walls" class="rm-s-wall_built" d="M{s[0][0]},{s[0][1]} L{s[1][0]},{s[1][1]}"/>')
for x,y in((1280,1056),(1152,1120),(1280,1120)): door('upper-caves',x,y,1,HIf)
door('upper-caves',1376,1344,0,HIf)
for x,y in((960,864),(768,1056),(768,864)): door('lower-caves',x,y,1,LOWf)
door('lower-caves',864,1088,0,LOWf)
head=open('drawing.svg').read();head=head[:head.index('</svg>')]
nm={'lower-caves':'Lower caves','high-tunnel':'High tunnel','upper-caves':'Upper caves','west-canyon':'West canyon','east-canyon':'East canyon','lava-cavern':'Lava cavern','lava-pools':'Lava pools'}
open('out/drawing.svg','w').write(head+'\n'.join(f'<g id="{k}" data-name="{nm[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in G.items())+'\n</svg>\n')
