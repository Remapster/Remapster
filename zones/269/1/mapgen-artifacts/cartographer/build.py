import re
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import polygonize, unary_union
T={}
for l in open('scratch/traced.txt'):
    i,d=l.split(' ',1); T[i]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def seg(i,a,b,drop=''):
    "traced points of wall-t<i> from a to b, some dropped"
    L=T['wall-t'+i]; a,b=P(a)[0],P(b)[0]; d=set(P(drop)); i0=L.index(a); i1=L.index(b,i0)
    return [p for p in L[i0:i1+1] if p not in d]
W=[] # id, area, pts, closed, extra
def w(i,a,pts,closed=False,**k):
    out=[]
    for p in pts:
        if not out or out[-1]!=p: out.append(p)
    W.append((i,a,out,closed,k))
N,WE,M,E_,S,SE='north-caves west-caves middle-caves east-caves south-caves southeast-cave'.split()
w('wall-tb74e0',N,P('974,653')+seg('b74e0','974,647','884,587'))
w('wall-taf1e3',N,seg('af1e3','897,586','940,653')+P('942,668 945,678 952,686'))
w('wall-t81b34',N,seg('81b34','952,686','1004,748','956,688 1001,733 1004,742')+P('1008,754'))
w('wall-t5fdcf',N,P('1036,744 1034,750 1026,755 1019,758 1008,754'))
w('wall-t0d5f5',N,P('855,790 848,793')+seg('0d5f5','839,788','1036,744','837,754 869,747 870,746 869,743 875,745 881,752'))
w('wall-t539d8',M,seg('539d8','974,653','1262,867','1025,669 1269,877 1264,872 1153,885')+seg('539d8','1262,857','1254,803')+P('1254,796 1257,788'))
w('wall-t1c9f6',WE,seg('1c9f6','855,790','850,874')+P('839,869'))
w('wall-tf0e29',WE,P('818,867 812,866 782,875 775,877'))
w('wall-tea69b',WE,P('775,877 776,887 772,899 775,916 787,920 807,920'))
w('wall-tfb86f',WE,seg('fb86f','807,920','706,1362','818,931 883,1029')+P('706,1350 710,1339'))
w('wall-t549f4',S,seg('549f4','710,1339','528,1371','707,1316 683,1298'))
w('wall-3',S,seg('549f4','530,1385','888,1544','578,1355'))
w('wall-4',S,seg('549f4','901,1547','1160,1325','919,1513 963,1480 1038,1371 1017,1390 1036,1317 946,1330 947,1342')[:]+P('1172,1321 1183,1320 1193,1324'))
w('wall-t3cd93',S,P('1197,1184')+seg('3cd93','1194,1176','1223,1352','1193,1133'))
w('wall-5',S,P('1206,1353 1204,1349 1201,1333 1193,1324'))
w('wall-tf30c3',M,P('1229,1184')+seg('f30c3','1228,1177','1136,946','1230,1139 1070,918 1078,905 1074,906 1073,905 1074,901 1132,934 1132,940 1136,940 1135,944'))
w('wall-t5c6d9',E_,seg('5c6d9','1199,1008','1140,949','1200,1004 1196,1004 1154,947 1147,949 1144,950 1194,995 1204,1013')+P('1136,946'))
w('wall-t390aa',E_,seg('390aa','1292,1046','1215,1014')+P('1204,1013 1199,1008'))
w('wall-6',E_,P('1329,1049 1321,1046 1292,1046'))
w('wall-td4d23',E_,P('1349,1050 1357,1054 1386,1046 1391,1046 1397,1038 1395,1034'))
w('wall-tdd68d',E_,P('1395,1034 1398,1023 1394,1012 1395,1004'))
w('wall-7',E_,P('1400,985 1403,975 1398,964 1393,939 1380,939 1370,935 1352,939 1351,943'))
w('wall-td2ee4',E_,P('1351,943')+seg('d2ee4','1352,952','1274,942','1227,982')+P('1284,940 1291,931'))
w('wall-t38fa3',E_,seg('38fa3','1471,861','1291,931','1327,871 1324,881 1455,856 1449,858'))
w('wall-t68687',E_,seg('68687','1471,803','1346,652','1415,820 1416,819 1456,808 1449,807')+P('1337,654 1322,660'))
w('wall-t3b8d9',E_,P('1471,803 1480,800 1490,800 1499,805')+T['wall-t3b8d9']+P('1499,858 1490,864 1480,864 1471,861'))
w('wall-t9de60',E_,P('1322,660 1318,668')+seg('9de60','1318,675','1273,782','1321,678 1326,748 1267,718 1348,791 1294,725')+P('1264,785 1257,788'))
w('wall-t9b9d6',WE,P('1031,851 1030,843 1026,835')+seg('9b9d6','1025,823','887,881'))
w('wall-tf64f8',M,P('1023,874 1021,878')+seg('f64f8','1026,893','886,904','1087,999 1096,1075 1095,1072 844,927')+P('885,895 887,881'))
# closed: pits and rock
w('wall-t7b60f',WE,P('818,867 818,860 810,852 810,846 815,840 826,842 835,849 838,864 839,869 841,877 841,887 833,887 821,892 814,891 812,883'),True,pit=1)
w('wall-8',M,P('1031,851 1043,850 1048,871 1048,880 1040,880 1030,876 1023,874 1014,875 1013,879 1008,882 1002,882 996,877 998,866 1005,857 1016,854 1024,853'),True,pit=1)
w('wall-tce666',E_,P('1377,978 1385,976 1394,980 1400,985 1408,982 1411,977 1416,974 1422,974 1428,979 1426,990 1419,999 1404,1002 1395,1004 1380,1005 1380,998 1376,984'),True,pit=1)
w('wall-t71b7e',E_,P('1326,1033 1347,1028 1355,1028 1355,1038 1349,1050 1350,1060 1355,1063 1358,1068 1358,1074 1353,1080 1342,1078 1333,1071 1331,1056 1329,1049 1326,1042'),True,pit=1)
for i,a in (('68210',E_),('1920f',M),('441ea',E_),('1f289',N),('0392b',E_)): w('wall-t'+i,a,T['wall-t'+i],True,pit=1)
w('wall-tfa71a',E_,T['wall-tfa71a'],True)
w('wall-1',SE,P('1197,1184 1200,1198 1194,1207 1194,1230 1202,1245 1215,1256 1232,1260 1250,1256 1258,1250 1264,1249 1265,1242 1270,1239 1276,1240 1282,1246 1282,1254 1267,1274 1264,1296 1270,1312 1286,1327 1298,1330 1322,1330 1350,1326 1380,1320 1387,1322 1392,1330 1400,1334 1408,1334 1416,1330 1420,1319 1426,1309 1424,1300 1404,1292 1393,1296 1385,1304 1370,1303 1358,1300 1358,1270 1354,1246 1342,1232 1326,1229 1301,1229 1292,1221 1278,1223 1263,1218 1250,1238 1234,1240 1230,1235 1229,1184'))
w('wall-2',SE,P('1285,1274 1302,1262 1306,1266 1321,1267 1322,1282 1314,1294 1289,1294 1284,1290'),True)
# across the way: two ivy ledges, the pool's shore
w('ledge-1',S,P('1003,1312 1036,1312'))
w('ledge-t3cd93',SE,P('1197,1184 1229,1184'))
w('wall-t9e071',E_,P('1451,805 1452,816 1452,840 1451,858'))
# put the ends of the cross lines on the walls as points
def insert(i,p):
    for k,(j,a,pts,c,x) in enumerate(W):
        if j==i and p not in pts:
            d=[LineString(pts[n:n+2]).distance(Point(p)) for n in range(len(pts)-1)]
            n=d.index(min(d)); print(i,p,'off by',round(min(d),1)); pts.insert(n+1,p)
insert('wall-tf64f8',(1003,1312)); insert('wall-4',(1036,1312))
insert('wall-t68687',(1451,805)); insert('wall-t38fa3',(1451,858))
C={'morimar':(N,'884,587 878,593 868,597 852,597 836,597 838,616 856,617 871,612 884,603 892,594 897,586'),
'yahse-east':(S,'1206,1353 1213,1365 1224,1377 1238,1385 1254,1385 1268,1383 1268,1366 1254,1367 1240,1365 1229,1358 1223,1352'),
'yahse-south':(S,'888,1544 892,1555 900,1564 914,1573 930,1577 948,1577 948,1559 930,1560 917,1557 906,1552 901,1547'),
'cirdas':(S,'528,1371 515,1379 507,1393 500,1404 499,1418 502,1431 516,1431 518,1420 517,1402 522,1391 530,1385')}
lines=[LineString(p+([p[0]] if c else [])) for _,_,p,c,_ in W]
ext=[LineString([P(v)[0],P(v)[-1]]) for _,v in C.values()]
F=list(polygonize(unary_union(lines+ext)))
ends={}
for l,(i,_,p,c,_) in zip(lines,W):
    assert l.is_simple,(i,'crosses itself')
    if not c:
        for e in (p[0],p[-1]): ends.setdefault(e,[]).append(i)
for e,i in ends.items():
    if len(i)==1 and not any(e in p for j,_,p,_,_ in W if j!=i[0]): print('open end',e,i)
def face(x,y):
    f=[f for f in F if f.contains(Point(x,y))]; return f[0]
main=unary_union([face(1020,940),face(1022,1350)]); se=face(1210,1210)
print('main',main.geom_type,len(main.interiors),main.area/2.56,'se',se.area/2.56)
def d(pts,z=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if z else '')
def poly(g): return ' '.join(d([(round(x),round(y)) for x,y in r.coords[:-1]],True) for r in [g.exterior,*g.interiors])
G={}
def put(a,s): G.setdefault(a,[]).append(s)
put(M,f'<path id="floor-1" class="rm-f-floor_field" fill-rule="evenodd" data-layer="floor-L0" d="{poly(main)}"/>')
put(SE,f'<path id="floor-2" class="rm-f-floor_field" fill-rule="evenodd" data-layer="floor-L0" d="{poly(se)}"/>')
for n,(k,(a,v)) in enumerate(C.items(),3): put(a,f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" d="{d(P(v),True)}"/>')
for i,a,p,c,x in W: put(a,f'<path id="{i}" class="rm-s-wall" data-layer="walls"'+(' data-pit="1"' if x.get('pit') else '')+f' d="{d(p,c)}"/>')
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
body=''.join(f'\n<g id="{a}" data-name="{a.replace("-"," ").capitalize()}">\n'+'\n'.join(G[a])+'\n</g>' for a in (M,N,WE,E_,S,SE))
open('out/drawing.svg','w').write(head+body+'\n</svg>\n')
