import re,json,sys
from shapely.geometry import *
from shapely.ops import unary_union,polygonize,linemerge
from shapely import set_precision
T={}
for l in open('walls.svg'):
    m=re.search(r'id="(wall-t\w+)".*? d="([^"]+)"',l)
    if m:
        pts=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]
        if 'Z' in m[2]: pts.append(pts[0])
        T[m[1][5:]]=pts
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def cutt(k,a=None,b=None,pre='',post=''):
    p=T[k]; i=p.index(P(a)[0]) if a else 0; j=p.index(P(b)[0]) if b else len(p)-1
    return P(pre)+p[i:j+1]+P(post)
L=[] # (area, cls, id|None, pts, kind)
W='rm-s-wall';B='rm-s-wall_built';E='rm-s-water_edge'
def add(area,pts,id=None,cls=W,kind='wall'): L.append([area,cls,id,pts,kind])
# --- natural walls on the traced lines
add('north-west',cutt('tbdc30',post='727,950'),'tbdc30')
add('north-west',cutt('t5c988',b='1039,854',pre='951,854',post='1049,857'),'t5c988')
add('north-west',cutt('t85f70'),'t85f70')
add('north-west',cutt('t1aad4'),'t1aad4')
add('north-west',cutt('t7f193',b='788,1038',post='785,1049'),'t7f193')
add('north-west',cutt('t9e4cd',b='811,1037',pre='',post='807,1047'),'t9e4cd')
add('north-west',cutt('t1c9d9',a='1046,969',post='920,845'),'t1c9d9')
add('north-west',P('1050,873')+T['t5694e'],'t5694e')
add('south-west',cutt('tff94f',a='788,1082',b='778,1108',pre='793,1065 795,1069',post='776,1108 768,1113'),'tff94f')
add('south-west',cutt('tff94f',a='785,1139',b='1149,1263',pre='768,1126 776,1132',post='1160,1261 1174,1262 1179,1261'),'tff94f.1')
add('south-west',cutt('t25fb7',a='977,1124',pre='982,1117'),'t25fb7')
add('south-west',cutt('te9b2d')+[T['te9b2d'][0]],'te9b2d')
add('south-west',cutt('t295d0')+[T['t295d0'][0]],'t295d0')
add('south-west',cutt('tf2901',pre='1175,1240'),'tf2901')
add('south-west',cutt('t323f0',pre='1101,1246',post='1058,1203'),'t323f0')
add('south-west',cutt('td8c1e',post='1067,1131 1072,1128'),'td8c1e')
add('pond-yard',cutt('t0022b',a='1348,793',b='1089,850',post='1076,849 1068,844 1062,853'),'t0022b')
add('pond-yard',cutt('t9b18d',post='1376,919'),'t9b18d')
add('pond-yard',cutt('t3ba7e',post='1515,967'),'t3ba7e')
add('pond-yard',cutt('t35a38',a='1080,875',pre='1064,870'),'t35a38')
add('pond-yard',cutt('tb0466',a='1131,1045',pre='1120,1047 1126,1045',post='1122,1006 1117,1011'),'tb0466')
add('pond-yard',cutt('tf1f99',b='1212,1234',post='1204,1234 1195,1227 1187,1231'),'tf1f99')
add('pond-yard',P('1240,1057 1257,1057'),None)
add('south-east',cutt('t3c099'),'t3c099')
add('south-east',cutt('tfa796',b='1255,1311'),'tfa796')
add('south-east',cutt('td8975'),'td8975')
add('south-east',cutt('tb2d6b'),'tb2d6b')
add('north-river',P('1132,717 1125,734 1119,746 1114,752'),'t87a67')
# --- river
R='river'
add(R,P('538,926 548,921 554,938 547,948 552,960 554,971 547,983 543,996 539,1005 547,1012 551,1017 556,1038 559,1041 581,1049 588,1045 594,1048 599,1053 612,1057 621,1061 629,1052 634,1048 653,1045 671,1031 689,1042 703,1047 719,1044 735,1031 753,1042 765,1047 779,1047 785,1049 790,1051 798,1046 807,1047 819,1047 835,1047 852,1039 863,1031 881,1042 900,1048 908,1045 914,1048 919,1053 932,1057 941,1061 950,1051 957,1047 962,1047 981,1052'))
add(R,P('530,932 538,926'))
add(R,P('532,937 537,941 534,951 534,964 531,974 519,992 521,997 529,1007 534,1017 537,1045 530,1053 527,1059 530,1070 538,1078 538,1088'))
add(R,P('551,1088 543,1062 560,1057 566,1057 571,1063 589,1069 595,1072 609,1081 622,1072 627,1067 646,1064 659,1051 668,1055 681,1058 685,1063 693,1067 709,1064 715,1061 723,1051 732,1055 745,1058 749,1063 757,1067 768,1065 780,1063 793,1065 798,1065 805,1067 818,1063 827,1064 836,1064 843,1061 851,1051 860,1055 873,1058 877,1063 886,1067 897,1065 909,1069 915,1072 929,1081 941,1072 945,1068 970,1066 978,1062 982,1062 984,1066 985,1079 981,1085 981,1100 982,1117'))
add(R,P('960,663 972,669 979,667 982,662 993,665 999,668 1000,672 993,678 993,687 999,696 1002,708 1002,713 999,723 1008,733 1017,730 1023,727 1044,730 1055,719 1067,722 1084,729 1097,729 1104,721 1110,718 1132,717'))
add(R,P('1114,752 1105,755 1100,748 1095,745 1074,742 1063,735 1057,752 1060,757 1063,763 1069,780 1071,790 1075,791 1081,801 1072,813 1068,817 1065,836 1059,847 1062,853 1065,859 1065,866 1064,870 1063,884 1065,896 1062,902 1066,906 1064,913 1059,919 1055,932 1051,941 1059,948 1063,953 1065,958 1065,969 1071,971 1078,975 1091,975 1100,972 1107,980 1113,984 1114,991 1114,1005 1117,1011 1114,1023 1114,1034 1119,1046 1120,1047 1123,1050 1126,1066'))
add(R,P('1065,969 1068,978 1075,983 1100,983 1107,986 1114,991'))
add(R,P('960,681 968,682 979,679 983,684 986,695 983,704 988,714 986,722 983,730 988,743 1001,737 1018,744 1034,746 1040,749 1042,755 1048,771 1045,779 1048,786 1054,791 1057,804 1061,813 1051,821 1048,828 1046,842 1050,854 1049,857 1047,864 1050,873 1051,877 1046,885 1046,898 1043,909 1040,915 1031,928 1033,933 1044,945 1047,959 1046,969 1047,974 1047,988'))
add(R,P('1126,1066 1131,1067 1137,1068 1142,1068'))
add(R,P('1137,1068 1139,1074 1139,1088 1135,1101 1129,1104 1125,1114 1129,1126 1127,1141 1130,1160 1127,1171 1138,1178 1143,1178 1153,1175 1164,1181 1171,1179 1174,1174 1192,1180 1182,1195 1191,1207 1193,1215 1192,1222 1187,1231 1192,1243 1194,1252'),'t9de3b')
add(R,P('1072,1128 1099,1125 1106,1127 1116,1134 1118,1139 1111,1149 1112,1154 1117,1164 1110,1174 1113,1185 1116,1192 1128,1185 1135,1185 1145,1192 1157,1194 1171,1191 1175,1196 1178,1205 1175,1213 1174,1226 1175,1240 1174,1249 1179,1261 1174,1269 1176,1287 1183,1297 1183,1307 1177,1316 1193,1322 1213,1320 1229,1323 1234,1331 1238,1338 1239,1345 1232,1363 1223,1376 1233,1391 1237,1397 1241,1418 1231,1426 1228,1434 1233,1456'))
add(R,P('1255,1311 1250,1325 1253,1339 1256,1341 1256,1347 1258,1355 1256,1361 1251,1367 1247,1380 1243,1389 1254,1399 1257,1406 1259,1414 1263,1422 1268,1423 1265,1437 1265,1450'))
# --- the abbey's island: river edge, the ledge over the cobbled path, the mound
A='abbey'
add(A,P('994,1060 993,1066 998,1075 998,1094 1006,1100 1015,1106 1028,1108 1039,1113 1043,1116 1052,1116 1064,1115 1078,1113 1101,1107 1110,1111 1117,1117 1119,1110 1119,1097 1122,1086 1116,1083 1114,1079 1104,1064 1110,1060 1112,1053 1111,1043 1106,1039 1098,1038 1102,1011 1098,1004 1080,1004 1076,1002 1073,994 1067,995 1060,991'))
add(A,P('994,1060 1003,1056 1006,1045 1010,1037 1008,1024 1012,1015 1022,1009 1040,1002 1048,1007 1055,1007 1057,997 1060,991'))
add(A,P('1074,1033 1079,1046 1073,1056 1071,1062 1076,1068 1079,1067 1082,1076 1086,1085 1086,1090 1082,1098 1072,1104 1059,1107 1049,1105 1037,1097 1030,1090 1027,1084 1014,1084 1009,1078 1012,1069 1017,1062 1014,1053 1015,1046 1021,1037 1027,1036 1030,1027 1030,1022 1040,1014 1049,1014 1062,1017 1067,1021 1069,1027'))
add(A,P('1064,1033 1069,1027 1073,1022 1090,1033'),None,B)
add(A,P('1070,1038 1074,1033 1076,1030 1086,1037'),None,B)
# ledges between bridge heads and the low banks
add(A,P('982,1117 990,1124 996,1126 1006,1129'))
add(A,P('1041,1126 1052,1131 1060,1131 1067,1131'))
# --- shore lines
for s in ['538,926 544,931 550,939 554,938','531,974 532,998 534,1017','530,1053 536,1056 550,1056 558,1050 565,1052 571,1063','595,1072 605,1069 627,1067','653,1045 671,1044 689,1042','719,1044 738,1043 753,1042','835,1047 860,1044 881,1042','909,1069 930,1069 945,1068','984,1066 990,1082 987,1100 982,1117',
 '979,667 989,673 993,678','988,714 990,725 996,734 1001,737','1071,790 1069,802 1068,817','1043,909 1043,930 1044,945','1117,1164 1118,1176 1128,1185','1171,1179 1180,1184 1182,1195','1183,1307 1190,1313 1202,1321','1232,1363 1236,1378 1237,1397','1231,1426 1240,1434 1241,1444 1239,1454 1233,1456','1257,1406 1254,1412 1247,1428 1254,1427 1253,1439 1255,1444 1265,1450',
 '1047,988 1060,991','981,1052 990,1052 994,1060','1248,1295 1247,1316 1242,1328 1242,1331 1253,1339','1055,719 1056,738 1050,752 1053,758 1063,763',
 '996,1126 1002,1124 1012,1118 1024,1120 1039,1120 1052,1131','1067,1131 1067,1125 1072,1121 1082,1121 1099,1117 1113,1125 1116,1134','1126,1066 1126,1078 1133,1088 1129,1104']:
    add(R,P(s),None,E,'shore')
add('pond-yard',P('1249,1042 1258,1038 1267,1034 1267,1015 1273,1005 1284,1000 1292,991 1305,1008 1309,1012 1316,1014 1324,1012 1328,994 1320,984 1311,975 1301,972 1287,972 1281,968 1268,973 1249,970 1241,975 1232,983 1229,988 1229,1019 1230,1027 1237,1035 1249,1042'),'t072eb',E,'pond')
# --- huts, gates
huts=['tdc470','t9f61b','ta14f0','t4ae17','t1e689','t85b39','tbbd5a','t4fc0c','t45a0b','tdc354','t6c7fd','tee0cd']
for h in huts:
    p=T[h]
    if h=='tee0cd': p=P('903,1135 909,1143 892,1157 886,1150 903,1135')
    x=p[0][0]
    add('north-west' if p[0][1]<1000 else 'pond-yard' if h=='tdc354' else 'south-west' if x<1000 else 'south-east',p,h,B,'hut')
add('pond-yard',P('1298,860 1291,860'),'t3c513',B); add('pond-yard',P('1315,860 1307,860'),'t88408',B)
add('south-west',P('776,1108 776,1116'),'t47c9a',B); add('south-west',P('776,1124 776,1132'),'t09954',B)
closers=[LineString(P(s)) for s in ['530,932 532,937','960,663 960,681','1233,1456 1265,1450','538,1088 551,1088','768,1113 768,1126','1348,793 1350,805','1069,1027 1074,1033']]
ctx=[('river','538,1088 551,1088 552,1100 549,1112 550,1124 537,1124 538,1112 536,1100'),('south-west','768,1113 768,1126 732,1127 732,1112'),
 ('pond-yard','1348,793 1358,791 1363,787 1361,770 1364,752 1362,740 1391,740 1391,758 1388,776 1387,790 1391,803 1388,812 1380,817 1371,813 1362,806 1350,805')]
bridges={'t-west':('river','797,1040 805,1040 805,1072 797,1072'),'n':('river','1036,859 1036,867 1075,867 1075,859'),
 'ne':('river','1095,1010 1119,992 1124,999 1100,1017'),'e':('river','1106,1052 1134,1052 1134,1060 1106,1060'),
 's':('river','1052,1110 1060,1110 1060,1138 1052,1138'),'sw':('river','1010,1095 1017,1099 989,1135 982,1130'),'se':('river','1164,1243 1200,1243 1200,1252 1164,1252')}
# --- faces
allw=unary_union([LineString(p) for _,_,_,p,k in L]+closers)
faces=list(polygonize(allw))
wk=json.load(open('walkable.geojson')); walk=unary_union([shape(f['geometry']).buffer(0) for f in wk['features']])
hutp=[Polygon(p) for _,_,_,p,k in L if k=='hut']; pond=[Polygon(p) for _,_,_,p,k in L if k=='pond']
floor=[];river=[]
for f in faces:
    r=f.intersection(walk).area/f.area
    c=f.representative_point()
    if any(h.contains(c) for h in hutp+pond): continue
    if r>.45: floor.append(f)
    elif f.contains(Point(700,1056)) or f.contains(Point(1056,900)) or f.contains(Point(1183,1220)) : river.append(f)
    if f.area>25 and (.1<r<.75 or r>.45): print('face',round(f.area),round(r,2),[round(v) for v in f.bounds],'floor' if r>.45 else '-')
fl=unary_union(floor); rv=unary_union(river)
print('river',rv.area,[round(v) for v in rv.bounds],'floor',fl.area,fl.geom_type)
miss=walk.difference(fl).difference(rv).buffer(-1.5)
for g in getattr(miss,'geoms',[miss]):
    if g.area>15: print('walkable not drawn',round(g.area),[round(v) for v in g.bounds])
rd=lambda p:(round(p[0]),round(p[1]))
def D(pts,close=False):
    o=[]
    for p in map(rd,pts):
        if not o or o[-1]!=p:o.append(p)
    if close and o[0]==o[-1]:o.pop()
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if close else '')
out={a:[] for a in ['north-west','north-river','river','abbey','south-west','pond-yard','south-east']}
names={'north-west':'North-west yard','north-river':'North pit','river':'River','abbey':'Abbey grounds','south-west':'South-west yard','pond-yard':'Pond yard','south-east':'South-east yard'}
seeds={'pond-yard':(1310,1020),'south-east':(1440,1160),'south-west':(840,1200),'north-west':(760,880),'abbey':(1055,1010)}
n=[0]
def fid(): n[0]+=1; return f'floor-{n[0]}'
def polyd(g): return ' '.join(D(r.coords,True) for r in [g.exterior,*g.interiors])
for g in sorted(getattr(fl,'geoms',[fl]),key=lambda g:-g.area):
    out['river'].insert(len(out['river']),f'<path id="{fid()}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{polyd(g)}"/>')
for a,s in ctx: out[a].append(f'<path id="{fid()}" class="rm-f-floor_field" data-layer="context" d="{D(P(s),True)}"/>')
hide=[];railn=0
used=set(i for _,_,i,_,_ in L if i)
walls=[]
for k,(a,s) in bridges.items():
    q=Polygon(P(s)); span=q.intersection(rv)
    span=max(getattr(span,'geoms',[span]),key=lambda g:g.area)
    hide.append(q)
    out[a].append(f'<path id="{fid()}" class="rm-f-floor_built" data-layer="floor-L1" d="{D(span.exterior.coords,True)}"/>')
    pt=P(s); ed=[LineString([pt[i],pt[(i+1)%4]]) for i in range(4)]
    for e in sorted(ed,key=lambda e:-e.length)[:2]:
        r=e.intersection(span.buffer(.01))
        r=max(getattr(r,'geoms',[r]),key=lambda g:g.length)
        walls.append((a,B,None,[rd(r.coords[0]),rd(r.coords[-1])],'walls'))
hid=unary_union(hide)
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [list(g.coords)]
    gs=[x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString']
    if not gs: return []
    m=linemerge(gs); return [list(x.coords) for x in getattr(m,'geoms',[m])]
for a,c,i,p,k in L:
    ls=LineString(p)
    if k=='hut' or k=='pond' or not ls.intersects(hid): walls.append((a,c,i,p,'walls')); continue
    vis=lines(ls.difference(hid)); inn=lines(ls.intersection(hid))
    for j,q in enumerate(vis): walls.append((a,c,(i if i is None or j==0 else f'{i}.{j+5}'),q,'walls'))
    for q in inn:
        if LineString(q).length<2: continue
        # only the river's own edge runs on under the bridge
        if a in('river','abbey') and c!=E: walls.append((a,c,None,q,'walls-hidden'))
# ids for the redrawn river lines: the traced line they follow
tl={k:LineString(v) for k,v in T.items()}
cnt=0
for a,c,i,p,ly in walls:
    ls=LineString(p)
    if ls.length<2: continue
    if i is None and c!=B:
        best=max(((ls.intersection(t.buffer(2.5)).length,k) for k,t in tl.items() if k not in used),default=(0,''))
        if best[0]>.4*tl[best[1]].length and best[0]>8: i=best[1]; used.add(i)
    if i: ii='wall-'+i
    else: cnt+=1; ii=f'wall-{cnt}'
    closed=rd(p[0])==rd(p[-1])
    out[a].append(f'<path id="{ii}" class="{c}" data-layer="{ly}" d="{D(p,closed)}"/>')
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
body=''
for a in out:
    # floor of the whole ground first
    body+=f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(out[a])+'\n</g>\n'
# river group carries the ground, so it comes first
gs=re.findall(r'<g id=.*?</g>\n',body,re.S); gs.sort(key=lambda s:'id="river"' not in s)
open('out/drawing.svg','w').write(head+''.join(gs)+'</svg>\n')
print('walls',len(walls),'floors',n[0])
