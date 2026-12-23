# builds out/drawing.svg: hand-chosen wall points, floors from the same points
import re
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import polygonize, unary_union
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
A=[("west-tunnel","West Tunnel"),("west-pool-room","West Pool Room"),("middle-tunnel","Middle Tunnel"),("north-pool-room","North Pool Room"),("north-tunnel","North Tunnel"),("east-hall","East Hall"),("cavern","Cavern"),("cavern-tunnel","Cavern Tunnel and Bridge"),("south-tunnel","South Tunnel"),("south-chamber","South Chamber")]
W=[ # area, traced id or auto, points
("west-tunnel","9a69e","470,531 497,532 506,537 521,550 525,562 527,585 534,606 553,628 575,643 600,657 627,658 641,666 650,679 654,692 654,721 659,750 664,762"),
("west-tunnel","9a69e","470,493 488,494 503,499 526,514 541,529 561,568 564,592 579,614 593,620 643,624 664,622 700,624 748,621 757,609 767,588 780,582 806,590 816,600 815,614 806,625 784,622 777,630 777,645 762,646 746,657 706,660 695,667 686,680 690,700 691,725 695,748 701,765"),
("west-pool-room","9a69e","664,762 676,780 688,810 686,836 691,857 703,870 724,880 742,881 752,878 789,892"),
("west-pool-room","04591","701,765 713,780 722,785 755,778 766,770 775,765 787,767 795,764 806,771 802,782 800,798 794,812 788,820"),
("west-pool-room","ef42e","788,820 787,838 784,851 803,868"),
("middle-tunnel","5bd2f","803,868 822,873 850,877 885,878 928,884 942,898 946,914 945,940 948,997 968,1007 1002,1012 1018,1010 1040,1016 1058,1008 1076,1013 1095,1008 1145,1007 1164,997 1166,974 1166,945"),
("middle-tunnel","9a69e","789,892 816,908 849,915 884,915 904,931 909,943 910,1001 918,1018 944,1028 962,1037 1016,1041 1030,1043 1042,1054"),
("middle-tunnel","ece8a","1198,935 1203,962 1202,1008 1192,1020 1166,1028 1152,1036 1115,1040 1081,1040 1075,1053"),
("north-pool-room","ced5f","1015,756 1006,750 992,755 974,757 960,764 953,771 940,769 933,771 921,764 926,752 928,738 933,725 940,714"),
("north-pool-room","134de","940,714 941,700 946,683 957,667 966,658 985,654 1002,655 1021,663 1037,677 1042,690 1041,716 1052,757"),
("north-tunnel","5bd2f","1015,756 1028,771 1034,790 1038,812 1038,885 1055,909 1092,911 1135,913 1152,922 1162,933 1166,945"),
("north-tunnel","134de","1052,757 1064,774 1073,806 1074,845 1084,864 1102,877 1127,878 1159,883 1181,878 1204,881 1237,878 1271,878 1310,884 1326,898 1330,910 1330,957 1328,972 1333,988 1326,1014 1328,1039 1331,1100"),
("north-tunnel","ece8a","1198,935 1210,920 1223,913 1262,914 1281,924 1291,938 1294,951 1294,975 1299,992 1292,1008 1282,1025 1287,1042 1294,1066 1294,1097"),
("east-hall","ece8a","1294,1097 1290,1114 1281,1121 1252,1117 1230,1116 1208,1129 1186,1132 1173,1140"),
("east-hall","134de","1331,1100 1339,1114 1352,1118 1393,1116 1417,1112 1424,1078 1435,1061 1437,1048 1451,1047 1459,1037 1455,1018 1466,1008 1483,1008 1491,1024 1498,1046 1492,1059 1472,1067 1459,1077 1456,1099 1449,1113 1421,1144 1414,1166 1388,1186 1359,1188 1332,1192 1290,1183 1262,1187 1219,1190 1194,1196 1175,1194"),
("cavern-tunnel","9a69e","1042,1054 1042,1081 1037,1125 1040,1145 1045,1152 1043,1166 1036,1174"),
("cavern-tunnel","ece8a","1075,1053 1071,1092 1070,1113 1066,1133 1069,1147 1065,1160 1070,1172"),
("cavern","9a69e","1036,1174 1020,1175 1004,1165 982,1165 968,1172 944,1168 934,1163 915,1167 903,1159 890,1165 878,1159 852,1165 832,1174 822,1183 826,1198 814,1211 814,1227 820,1246 832,1258 846,1254 861,1267 880,1269"),
("cavern","0b174","880,1269 893,1262 921,1264 934,1247 946,1249"),
("cavern","c4ddc","946,1249 958,1264 980,1268 1000,1266 1022,1260 1038,1259"),
("cavern","ece8a","1070,1172 1087,1172 1113,1165 1131,1164 1149,1148 1161,1153 1173,1140"),
("cavern","134de","1175,1194 1168,1203 1172,1217 1160,1235 1171,1256 1153,1265 1143,1261 1120,1268 1107,1266 1089,1258 1076,1258"),
("cavern-tunnel","8ffcb","1036,1174 1046,1188 1051,1202 1049,1236 1038,1259"),
("cavern-tunnel","383d0","1070,1172 1064,1190 1061,1232 1066,1244 1076,1258"),
("cavern-tunnel","c4ddc","1038,1259 1046,1270 1042,1286 1043,1300 1040,1319 1041,1345 1037,1380"),
("cavern-tunnel","134de","1076,1258 1068,1270 1068,1283 1074,1291 1072,1322 1072,1351 1072,1380"),
("south-tunnel","c4ddc","1037,1380 1031,1391 988,1392 980,1389"),
("south-tunnel","134de","1072,1380 1086,1391 1145,1394 1165,1405 1180,1400 1188,1411 1195,1420 1191,1438 1199,1452 1200,1471"),
("south-tunnel","6fe9a","978,1430 990,1424 1019,1424 1036,1418 1050,1424 1068,1415 1093,1422 1122,1424 1136,1440 1146,1450 1158,1448 1165,1463 1171,1471"),
("south-chamber","c4ddc","980,1389 970,1381 954,1379 942,1358 933,1359 930,1363 920,1363 911,1359 902,1366 900,1382 890,1389"),
("south-chamber",None,"890,1389 882,1395 887,1404 887,1413 883,1424 885,1430 894,1435 893,1446 903,1453 917,1456 927,1449"),
("south-chamber","6fe9a","927,1449 945,1452 964,1435 978,1430"),
]
HID=[("cavern","b48f4","1036,1174 1054,1177 1070,1172"),("cavern","b48f4","1038,1259 1056,1255 1076,1258")]
SH=[("west-pool-room","755,778 750,790 752,804 761,814 773,823 788,820"),
("north-pool-room","974,757 980,750 981,738 976,726 966,716 955,711 940,714"),
("south-chamber","890,1389 899,1393 907,1388 912,1392 910,1400 902,1410 901,1420 895,1429 885,1430")]
POOL=[("middle-tunnel","1009,1025 1015,1022 1025,1025 1031,1031 1029,1035 1022,1034 1013,1030"),
("middle-tunnel","1079,1030 1088,1024 1094,1018 1103,1018 1107,1025 1101,1029 1089,1033 1081,1035"),
("cavern-tunnel","1049,1042 1054,1043 1056,1053 1053,1062 1049,1062 1047,1053"),
("cavern","832,1182 841,1177 850,1177 853,1183 849,1192 842,1201 835,1198 832,1191"),
("cavern","828,1229 835,1226 842,1228 853,1237 851,1245 842,1249 833,1247 828,1238"),
("cavern","883,1238 888,1228 896,1224 906,1230 919,1234 918,1239 908,1239 896,1244 885,1242"),
("cavern","951,1238 961,1231 968,1238 971,1244 981,1250 977,1257 969,1259 963,1256 960,1248"),
("cavern-tunnel","1058,1376 1061,1368 1065,1370 1066,1385 1062,1390 1058,1386"),
("south-tunnel","1006,1405 1014,1403 1024,1397 1032,1398 1033,1403 1023,1410 1016,1414 1009,1412"),
("south-tunnel","1081,1399 1086,1396 1093,1400 1101,1404 1099,1409 1091,1408 1084,1404"),
("south-tunnel","1148,1423 1156,1425 1162,1434 1161,1441 1155,1440 1153,1431"),
("south-tunnel","1174,1411 1179,1412 1182,1420 1187,1432 1181,1431 1175,1421"),
("south-chamber","908,1371 914,1369 931,1369 931,1374 924,1379 912,1379"),
("south-chamber","903,1436 912,1435 926,1439 926,1445 920,1449 911,1447 904,1442")]
def chaikin(p,closed,n=2):
    for _ in range(n):
        q=[]
        m=len(p)
        for i in range(m if closed else m-1):
            a,b=p[i],p[(i+1)%m]
            q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q if closed else [p[0]]+q[1:-1]+[p[-1]]
    return p
def smooth(s,closed):
    p=P(s)
    if closed:
        cx=sum(x for x,_ in p)/len(p); cy=sum(y for _,y in p)/len(p)
        p=[(cx+(x-cx)*1.08,cy+(y-cy)*1.08) for x,y in p]
    p=chaikin(p,closed)
    g=(Polygon(p) if closed else LineString(p)).simplify(.35)
    c=list(g.exterior.coords)[:-1] if closed else list(g.coords)
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q: o.append(q)
    return " ".join(f"{x},{y}" for x,y in o)
SH=[(a,smooth(p,False)) for a,p in SH]
POOL=[(a,smooth(p,True)) for a,p in POOL]
# walls that run on into each other become one line (a joint shows as a notch in the finished map)
from collections import Counter
W=[(a,t,P(p)) for a,t,p in W]
again=True
while again:
    again=False
    deg=Counter(e for w in W for e in (w[2][0],w[2][-1]))
    for i,w in enumerate(W):
        for j,v in enumerate(W):
            if i==j or again: continue
            for q in (v[2],v[2][::-1]):
                if w[2][-1]==q[0] and deg[q[0]]==2:
                    big=w if len(w[2])>=len(v[2]) and w[1] else (v if v[1] else w)
                    W[i]=(big[0],big[1],w[2]+q[1:]); W.pop(j); again=True; break
                if w[2][0]==q[0] and deg[q[0]]==2:
                    big=w if len(w[2])>=len(v[2]) and w[1] else (v if v[1] else w)
                    W[i]=(big[0],big[1],w[2][::-1]+q[1:]); W.pop(j); again=True; break
        if again: break
W=[(a,t," ".join(f"{x},{y}" for x,y in p)) for a,t,p in W]
CUT=["470,493 470,531","664,762 701,765","789,892 803,868","1042,1054 1075,1053","1166,945 1198,935","1015,756 1052,757","1294,1097 1331,1100","1173,1140 1175,1194","1037,1380 1072,1380","980,1389 978,1430","1171,1471 1200,1471"]
CTX=[("west-tunnel","470,493 456,491 424,489 424,526 441,528 470,531"),("south-tunnel","1171,1471 1200,1471 1200,1494 1175,1494")]
AT={"west-tunnel":(600,640),"west-pool-room":(740,830),"middle-tunnel":(930,960),"north-pool-room":(990,700),"north-tunnel":(1310,950),"east-hall":(1300,1150),"south-tunnel":(1050,1405),"south-chamber":(945,1410)}
fs=lambda pts,close=False:"M"+" L".join(f"{int(x)},{int(y)}" for x,y in pts)+(" Z" if close else "")
lines=[LineString(P(w[2])) for w in W+HID]+[LineString(P(c)) for c in CUT]+[LineString(P(s[1])) for s in SH]
faces=list(polygonize(unary_union(lines)))
face=lambda x,y:next(f for f in faces if f.contains(Point(x,y)))
FL=[(a,"floor-L0",face(*p)) for a,p in AT.items()]
br=face(1056,1220)
FL+=[("cavern","floor-L0",unary_union([face(900,1200),face(1120,1200),br])),
 ("cavern-tunnel","floor-L0",face(1056,1110)),("cavern-tunnel","floor-L0",face(1056,1320)),("cavern-tunnel","floor-L1",br)]
holes=[Polygon(P(p)) for _,p in POOL]
out={a:[] for a,_ in A}; n=0
def poly(f):
    o=[fs(r.coords[:-1],True) for r in [f.exterior,*f.interiors]]
    return " ".join(o)
for a,l,f in FL:
    if l=="floor-L0":
        f=f.difference(unary_union(holes)) 
    assert f.geom_type=="Polygon",(a,f.geom_type)
    n+=1; out[a].append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="{l}" fill-rule="evenodd" d="{poly(f)}"/>')
for a,p in CTX:
    n+=1; out[a].append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" d="{fs(P(p),True)}"/>')
seen={};k=0
from collections import Counter
tot=Counter(w[1] for w in W+HID)
def wid(t):
    global k
    if t is None: k+=1; return f"wall-{k}"
    seen[t]=seen.get(t,0)+1
    return f"wall-t{t}"+("" if tot[t]==1 else f".{seen[t]}")
for lay,L in (("walls",W),("walls-hidden",HID)):
    for a,t,p in L: out[a].append(f'<path id="{wid(t)}" class="rm-s-wall" data-layer="{lay}" d="{fs(P(p))}"/>')
for a,p in SH: out[a].append(f'<path id="{wid(None)}" class="rm-s-water_edge" data-layer="walls" d="{fs(P(p))}"/>')
for a,p in POOL: out[a].append(f'<path id="{wid(None)}" class="rm-s-water_edge" data-layer="walls" d="{fs(P(p),True)}"/>')
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
open('out/drawing.svg','w').write(head+"\n".join(f'<g id="{a}" data-name="{nm}">\n'+"\n".join(out[a])+"\n</g>" for a,nm in A)+"\n</svg>\n")
print(len(faces),n)
