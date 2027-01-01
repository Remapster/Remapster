import re
src=open('walls.svg').read()
T={m[0]:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[1])] for m in re.findall(r'<path id="(wall-t\w+)".*? d="([^"]+)"',src)}
def cut(i,a,b):
    p=T['wall-t'+i]; ia,ib=p.index(a),p.index(b)
    return p[ia:ib+1] if ia<=ib else p[ib:ia+1][::-1]
def rdp(p,t):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; L=((bx-ax)**2+(by-ay)**2)**.5 or 1
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L if (ax,ay)!=(bx,by) else ((x-ax)**2+(y-ay)**2)**.5 for x,y in p[1:-1]]
    m=max(d); k=d.index(m)+1
    return rdp(p[:k+1],t)[:-1]+rdp(p[k:],t) if m>t else [p[0],p[-1]]
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
G={}; NAMES={'cove':'The cove','west-cave':'West side cave','north-west-tunnel':'North-west tunnel','north-cave':'North side cave','south-tunnel':'Tunnel to Caedarva Mire','north-east-tunnel':'Tunnel to Arrapago Reef','headlands':'Headlands and rocks','pool-island':'Island in the pool','far-shore':'Far shore','north-shore':'Shore behind the north headland'}
def d(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def el(g,i,layer,cls,p,z=False,x=''): G.setdefault(g,[]).append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{x} d="{p if isinstance(p,str) else d(p,z)}"/>')
W='rm-s-wall'; F='rm-f-floor_field'; UN=' data-unreached="1"'
# the ring round the walked floor: (group, id, points, drawn)
R=[
('north-west-tunnel','wall-t96970',[(710,764)]+cut('96970',(711,746),(683,742))+[(681,764)],1),
('west-cave','wall-t96970-b',[(681,764)]+cut('96970',(649,766),(647,838))+P('655,847 670,845 684,844'),1),
('cove','wall-tc7fb7',P('684,844')+cut('c7fb7',(683,870),(941,1274)),1),
('south-tunnel','wall-tc7fb7-b',cut('c7fb7',(941,1274),(882,1299))+[(875,1300)],1),
('x','',P('875,1300 875,1324'),0),
('south-tunnel','wall-t42cde-b',[(875,1324)]+cut('42cde',(907,1326),(965,1273)),1),
('cove','wall-t42cde',cut('42cde',(965,1273),(1206,1038))+P('1210,1033 1212,1026'),1),
('cove','auto1',P('1212,1026 1203,1023 1190,1010 1175,1011 1167,1026 1151,1035 1138,1035 1127,1022 1118,1018 1107,1003 1111,991 1122,972 1133,964 1138,950 1151,950 1152,960 1162,977 1175,987 1208,990 1226,987 1240,974 1252,959 1267,949 1278,949 1283,953 1281,973 1290,982 1305,984 1324,968 1327,958'),1),
('cove','wall-t42cde-c',P('1327,958 1315,956')+cut('42cde',(1308,946),(1118,809)),1),
('north-east-tunnel','wall-t42cde-d',cut('42cde',(1118,809),(1234,787)),1),
('x','',P('1234,787 1208,787'),0),
('north-east-tunnel','wall-t42cde-e',cut('42cde',(1208,787),(1093,771)),1),
('cove','wall-t42cde-f',cut('42cde',(1093,771),(964,749)),1),
('north-cave','wall-t42cde-g',cut('42cde',(964,749),(939,749)),1),
('cove','wall-t42cde-h',cut('42cde',(939,749),(969,923))+P('975,931 981,938'),1),
('cove','auto2',P('981,938 985,922 998,909 998,896 981,886 974,871 974,857 983,852 997,848 1001,832 1010,822 1022,821 1029,827 1033,845 1049,848 1059,858 1058,872 1032,897 1027,908 1031,917 1043,918 1043,932 1064,951 1062,959 1047,972 1039,984 1034,1011 1042,1022 1042,1050 1046,1064 1054,1069 1049,1075 1028,1083 1027,1091 1037,1099 1043,1108 1058,1113 1059,1127 1049,1137 1035,1142 1028,1153 1028,1160 1021,1164 1008,1161 1002,1146 992,1143 990,1132 984,1127 970,1125 959,1130 949,1122 931,1126 914,1143 908,1155 895,1162 880,1162 871,1153 866,1139 856,1132 846,1130 845,1116 873,1102 883,1090 885,1045 880,1034 851,1006 845,998 846,985 855,976 871,973 876,954 881,949 893,948 899,954 897,974 906,983 920,984 940,968 944,957'),1),
('cove','wall-t42cde-i',P('944,957 931,956')+cut('42cde',(916,932),(773,915))+cut('42cde',(754,915),(710,848)),1),
('west-cave','wall-ta85b1',P('710,848 724,847 738,849 746,843')+cut('a85b1',(747,838),(715,769))+[(710,764)],1),
]
R[-2]=R[-2][:2]+(R[-2][2][:-1]+[(710,846)],1); R[-1]=R[-1][:2]+([(710,846)]+R[-1][2][1:],1)
R=[(g,i,[q for p in pts for q in ({(913,636):[(920,637),(914,647)],(798,1185):[(799,1181),(806,1186)]}.get(p,[p]))],dr) for g,i,pts,dr in R]
ring=[]
for g,i,p,dr in R:
    assert not ring or ring[-1]==p[0],(i,ring[-1],p[0])
    q=p if i.startswith('auto') else rdp(p,1.3)
    ring+=q if not ring else q[1:]
    if dr: el(g,i if not i.startswith('auto') else 'wall-shore-'+i[4:],'walls',W,q)
assert ring[0]==ring[-1]
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
def floor(outer,holes):
    s=area(outer); return ' '.join([d(outer,1)]+[d(h if area(h)*s<0 else h[::-1],1) for h in holes])
rocks=[('cove','wall-ted2d5','950,790 957,800 953,806 945,807 942,799'),('cove','wall-tcac86','1075,790 1083,791 1091,798 1078,805 1072,797'),('cove','wall-t1c0f7','824,917 832,921 827,933 813,927 816,920'),
('cove','wall-td1aaf','1097,1027 1103,1027 1108,1033 1105,1040 1098,1040 1095,1034'),
('west-cave','wall-t907af','693,816 701,815 709,822 708,829 700,833 691,831 687,823'),('west-cave','wall-t39e77','681,773 688,776 690,785 685,792 677,791 673,785 674,777'),
('north-cave','wall-t03751','935,650 944,651 949,660 945,668 935,671 926,664 927,655'),('north-cave','wall-t4cc74','955,688 966,686 975,694 975,702 969,710 959,711 952,702')]
for g,i,p in rocks: el(g,i,'walls',W,P(p),1)
G['cove'].insert(0,f'<path id="floor-cove" class="{F}" data-layer="floor-L0" d="{floor(ring[:-1],[P(r[2]) for r in rocks])}"/>')
cx=lambda g,i,p:G[g].insert(0,f'<path id="{i}" class="{F}" data-layer="context" d="{d(p,1)}"/>')
cx('south-tunnel','context-caedarva',P('875,1300 864,1299 850,1287 845,1278 836,1299 841,1308 850,1312 854,1321 862,1324 875,1324'))
cx('north-east-tunnel','context-arrapago',P('1208,787 1204,782 1195,775 1197,762 1198,749 1195,742 1221,742 1219,749 1221,757 1219,763 1221,774 1230,777 1234,787'))
for i,p in {'ledge-north-west':'930,824 940,819 951,823 974,814','ledge-north-east':'1055,780 1059,788 1057,800 1065,822','ledge-east-1':'1083,883 1080,897 1084,909','ledge-t1b71d':'1117,929 1128,927 1139,927','ledge-t5458d':'1166,917 1174,928 1180,940 1189,943 1201,937 1218,916 1220,902',
'ledge-west-1':'844,908 847,924 839,950','ledge-t74f1c':'803,1044 817,1047 833,1061 839,1076 826,1086 814,1097','ledge-t56a10':'794,1163 803,1160 815,1163 838,1166 855,1173','ledge-south-1':'895,1198 912,1201 933,1196','ledge-t91543':'935,1183 958,1186 975,1198 983,1202 992,1200 1000,1188',
'ledge-t99f7c':'1069,1152 1062,1165 1060,1185 1056,1204','ledge-tf4cb3':'1079,1092 1081,1100 1081,1114','ledge-east-2':'1098,1058 1110,1056 1126,1058','ledge-inlet':'1107,1003 1095,1008 1097,1027'}.items(): el('cove',i,'walls',W,P(p))
# headlands: the coast where rock meets water
el('headlands','wall-headland-pool','walls',W,P('944,957 954,959 965,967 990,974 1003,968 1004,955 1009,947 1005,939 997,936 988,939 981,938'))
el('headlands','wall-headland-north','walls',W,P('1327,958 1338,959 1349,967 1374,974 1387,968 1388,955 1393,947 1389,939 1381,936 1372,939 1365,938'))
el('headlands','wall-headland-south','walls',W,P('1212,1026 1220,1026 1221,1018 1217,1008 1221,1001 1227,998 1235,1003 1247,1004 1254,1018 1249,1040 1237,1055 1238,1066'))
for i,p in(('small','1333,984 1338,980 1345,981 1348,988 1344,994 1336,994'),('wreck','1412,952 1404,965 1406,985 1411,993 1423,996 1433,993 1442,982 1440,964 1435,952 1424,949'),('south','1278,1103 1285,1103 1291,1110 1290,1119 1284,1124 1276,1123 1271,1113')): el('headlands','wall-rock-'+i,'walls',W,P(p),1)
def un(g,parts,holes):
    ol=[]
    for i,p in parts: ol+=P(p)[:-1]
    G[g]=[f'<path id="floor-{g}" class="{F}" data-layer="floor-L0" d="{floor(ol,[P(h) for _,h in holes])}"/>']
    for i,p in parts: el(g,i,'walls',W,P(p),0,UN)
    for i,p in holes: el(g,i,'walls',W,P(p),1,UN)
isl='909,1070 925,1088 942,1090 952,1100 966,1104 989,1093 999,1075 996,1056 985,1046 984,1031 974,1022 970,1012 962,1009 952,1010 939,1022 926,1023 922,1031 920,1047 909,1057'
peak='944,1035 953,1035 960,1045 960,1055 951,1061 940,1053 936,1044'
G['pool-island']=[f'<path id="floor-pool-island" class="{F}" data-layer="floor-L0" d="{floor(P(isl),[P(peak)])}"/>']
el('pool-island','wall-island','walls',W,P(isl),1,UN); el('pool-island','wall-island-peak','walls',W,P(peak),1,UN)
un('north-shore',[('wall-north-shore-rock','1365,938 1352,926 1348,914 1337,911 1332,893 1324,889 1319,880 1304,875 1300,867 1318,869 1338,864 1358,867'),('wall-north-shore-bank','1358,867 1365,886 1378,891 1383,899 1383,909 1369,923 1365,938')],[])
rock1='1247,1111 1252,1122 1250,1136 1246,1146 1232,1147 1219,1140 1215,1126 1220,1114 1233,1109'
rock2='1268,1188 1284,1177 1294,1173 1298,1163 1295,1151 1286,1141 1275,1136 1263,1138 1256,1150 1256,1172 1261,1183'
r1,r2=P(rock1),P(rock2)
bank1='1238,1066 1247,1067 1264,1088 1261,1094 1262,1101 1258,1109 1247,1111'
bank2='1268,1188 1267,1217 1260,1228 1240,1241 1230,1244 1231,1254 1245,1259 1261,1275 1261,1286 1236,1296 1236,1306 1232,1318 1234,1325 1213,1349 1198,1350 1198,1358 1188,1365 1174,1359 1169,1350 1161,1346 1157,1338 1149,1333'
rk='1149,1333 1146,1312 1149,1291 1159,1277 1174,1270 1171,1236 1186,1209 1177,1187 1161,1171 1159,1154 1172,1132 1172,1112 1196,1095 1217,1090 1236,1077 1238,1066'
# floor runs along the landward sides of the two tall rocks
outer=P(bank1)+[r1[-1]]+r1[:4:-1][1:] if 0 else P(bank1)+P('1233,1109 1220,1114 1215,1126 1219,1140 1232,1147 1246,1146 1256,1150 1256,1172 1261,1183')+P(bank2)+P(rk)[1:-1]
G['far-shore']=[f'<path id="floor-far-shore" class="{F}" data-layer="floor-L0" d="{d(outer,1)}"/>']
for i,p in(('wall-far-shore-north',bank1),('wall-far-shore-gap','1246,1146 1256,1150'),('wall-far-shore-bank',bank2),('wall-far-shore-rock',rk),('ledge-far-shore','1190,1174 1201,1177 1220,1198 1221,1207 1211,1213 1199,1225')): el('far-shore',i,'walls',W,P(p),0,UN)
for i,p in(('wall-far-rock-north',rock1),('wall-far-rock-south',rock2)): el('far-shore',i,'walls',W,P(p),1,UN)
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]
for g in NAMES:
    if g in G: s+=f'\n<g id="{g}" data-name="{NAMES[g]}">\n'+'\n'.join(G[g])+'\n</g>'
open('out/drawing.svg','w').write(s+'\n</svg>\n'); print(len(ring),'ring points')
# ids: kind and number, traced ids keep theirs, cut pieces get .1, .2
t=open('out/drawing.svg').read(); n=[0]; seen={}
def nid(m):
    i=m[1]; k=re.match(r'(wall|ledge)-(t[0-9a-f]{5})(-\w)?$',i)
    if k: return f'id="{k[1]}-{k[2]}'+(f'.{ord(k[3][1])-97}' if k[3] else '')+'" class'
    n[0]+=1; kind='floor' if i.startswith(('floor','context')) else i.split('-')[0]
    return f'id="{kind}-{n[0]}" class'
open('out/drawing.svg','w').write(re.sub(r'id="([^"]+)" class',nid,t))
