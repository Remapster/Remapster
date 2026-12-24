import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
B='rm-s-wall_built'
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
D=lambda s,z=False:'M'+' L'.join(f'{x},{y}' for x,y in (P(s) if isinstance(s,str) else s))+(' Z' if z else '')
out={}; names={}
def area(a,n): names[a]=n; out[a]=[]
def add(a,id,layer,cls,d,extra=''): out[a].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
n={'wall':0,'ledge':0}
def wall(a,pts,id=None,z=False,layer='walls',extra=''):
    if not id: n['wall']+=1; id=f"wall-{n['wall']}"
    add(a,id,layer,B,D(pts,z),extra)
for a,t in [('street','Artisan Bridge'),('batallia-gate','Batallia gate'),('yard','Stables yard'),('west-court','West court'),('south-court','South-west court'),('east-alley','East alley'),('temple-terrace','Temple terrace'),('tower-plaza','Tower plaza'),('docks','Landings nobody reaches'),('room-443','Room 443')]: area(a,t)

# --- floors
strip='887,911 882,929 901,962 905,960 888,927 891,917 962,876 953,873'
yard=Polygon(P('953,873 962,876 990,927 912,972 905,960 901,962 882,929 887,911'))
street=unary_union([Polygon(P(s)) for s in [
 # gate passage, bridge
 '733,604 752,592 788,657 804,648 811,660 869,760 877,785 892,774 962,734 1001,803 940,838 962,876 978,934 985,947 1021,1006 1046,1064 1037,1069 1073,1132 1100,1116 1118,1149 1093,1163 1108,1191 1138,1211 1142,1217 1124,1227 1136,1248 1130,1257 1140,1276 1155,1270 1172,1276 1183,1296 1177,1312 1165,1318 1178,1314 1185,1327 1194,1344 1203,1358 1191,1364 1217,1408 1223,1405 1265,1479 1234,1496 1192,1421 1196,1418 1172,1376 1160,1383 1152,1369 1143,1353 1135,1338 1145,1331 1133,1337 1116,1335 1105,1315 1109,1295 1121,1288 1109,1267 1100,1270 1087,1247 1073,1254 1071,1250 1070,1224 996,1266 935,1161 922,1103 825,935 800,887 855,855 830,811 837,807 826,786 821,788 763,687 757,676 770,668',
 # shops the game map fills with gold (447 is inside the street)
 '776,846 832,814 855,855 800,887','726,914 757,896 790,953 758,971','787,957 825,935 856,989 818,1011','828,1016 861,997 890,1047 857,1067',
 '943,971 978,951 1012,1011 977,1031','1037,1069 1077,1046 1112,1108 1073,1132','852,1229 944,1176 974,1228 882,1281',
 # courts and alley
 '800,887 793,875 757,896 790,953 825,935','922,1103 805,1168 811,1178 850,1156 876,1200 846,1217 852,1229 944,1176 996,1266 1070,1224 1015,1120 940,1100',
 '977,1031 1160,925 1167,936 1145,948 1164,981 1172,977 1178,988 1037,1069 1032,1060 1000,1050',
 # ways to the two exits
 '1143,1353 1120,1368 1095,1387 1107,1399 1130,1382 1152,1369','1185,1327 1208,1315 1233,1305 1242,1321 1216,1331 1194,1344']])
street=street.buffer(2,join_style=2).buffer(-2,join_style=2).difference(yard)
for h in ['914,971 927,963 968,1035 955,1042','1131,1303 1149,1293 1156,1305 1138,1315','864,763 881,753 894,776 877,785',
          '809,795 826,786 837,807 820,817','887,1044 906,1033 914,1047 895,1058','940,1016 929,1022 936,1034 947,1028']:
    street=street.difference(Polygon(P(h)))
print(street.geom_type, street.is_valid, len(street.interiors) if street.geom_type=='Polygon' else [g.area for g in street.geoms])
def fd(g):
    gs=[g] if g.geom_type=='Polygon' else [q for q in g.geoms if q.area>20]
    return ' '.join(D([(round(x),round(y)) for x,y in list(r.coords)[:-1]],True) for q in gs for r in [q.exterior,*q.interiors])
F='rm-f-floor_built'
add('yard','floor-2','floor-L0',F,fd(yard))
add('street','floor-1','floor-L0',F,fd(street),' fill-rule="evenodd"')
add('yard','floor-3','floor-L1',F,D('911,809 948,872 955,870 962,876 891,917 888,927 905,960 900,965 879,929 884,910 889,906 852,844 854,840 842,820 857,811 870,832',True))
for i,(a,s) in enumerate([('batallia-gate','733,604 752,592 771,581 765,570 722,496 667,528 710,602 717,613'),
  ('tower-plaza','1095,1387 1070,1408 1040,1438 1053,1450 1082,1420 1107,1399'),
  ('tower-plaza','1233,1305 1258,1296 1290,1287 1294,1304 1265,1312 1242,1321')],4):
    add(a,f'floor-{i}','context',F,D(s,True))

# --- walls
g='batallia-gate'
wall(g,'697,609 710,602 717,613 733,604 770,668 757,676 763,687 749,697','wall-t6d099',True)
wall(g,'776,563 828,652 811,660 804,648 788,657 752,592 771,581 765,570','wall-tec3c4',True)
s='street'
wall(s,'763,687 821,788','wall-tbfa12')
wall(s,'809,795 826,786 837,807 820,817',None,True)
wall(s,'830,811 855,855 800,887 793,875','wall-t88071')
wall(s,'811,660 869,760','wall-t6c4e6')
wall(s,'864,763 881,753 894,776 877,785',None,True)
wall(s,'893,774 962,734 1001,803 940,838 962,876','wall-t52260')
wall(s,'825,935 922,1103','wall-tc2e3c')
wall(s,'887,1044 906,1033 914,1047 895,1058','wall-ted94b')
wall(s,'914,971 955,1042 968,1035 927,963','wall-taa00b')
wall(s,'940,1016 929,1022 936,1034 947,1028','wall-t14852')
wall(s,'978,934 985,947 943,971 977,1031 1160,925','wall-t0cad5')
wall(s,'1100,1116 1118,1149 1093,1163 1108,1191 1138,1211 1142,1217','wall-ta5795')
y='yard'
wall(y,'944,937 905,960 888,927 891,917 962,876 990,927 912,972','ledge-t2fae3')
wall(y,'932,916 944,937','wall-tf0b05')
wall('west-court','793,875 757,896 790,953 825,935','wall-tc2cbd')
c='south-court'
wall(c,'917,1117 904,1124','ledge-t9bb9f')
wall(c,'884,1136 811,1178 805,1168 922,1103','ledge-t02eec')
wall(c,'850,1156 876,1200',None)
wall(c,'884,1195 846,1217 852,1229 944,1176','wall-t10b73')
wall(c,'907,1191 941,1172','ledge-t9b372')
e='east-alley'
wall(e,'1160,925 1167,936 1145,948 1164,981 1172,977 1178,988 1037,1069','wall-t33cf5')
wall(e,'1032,1060 1073,1132 1100,1116','ledge-t46137')
t='temple-terrace'
wall(t,'941,1131 930,1137 926,1147 935,1161 996,1266 1070,1224','ledge-t5027f')
wall(t,'980,1110 996,1101 1004,1103 1008,1108','ledge-tdf4e0')
wall(t,'1015,1120 1069,1214 1071,1250 1073,1254','wall-tf53ff')
p='tower-plaza'
wall(p,'1142,1217 1124,1227 1136,1248 1154,1238',None,True)
wall(p,'1073,1254 1087,1247 1100,1270 1086,1277',None,True)
wall(p,'1136,1248 1130,1257 1140,1276 1155,1270 1172,1276 1183,1296 1177,1312 1165,1318 1178,1314 1185,1327 1208,1315 1233,1305','wall-tc85c8')
wall(p,'1100,1270 1109,1267 1121,1288 1109,1295 1105,1315 1116,1335 1133,1337 1145,1331 1135,1338 1143,1353 1120,1368 1095,1387','wall-td49b8')
wall(p,'1242,1321 1216,1331 1194,1344 1203,1358 1191,1364 1217,1408 1223,1405 1265,1479','wall-te4372')
wall(p,'1107,1399 1130,1382 1152,1369 1160,1383 1172,1376 1196,1418 1192,1421 1234,1496','wall-taf892')
wall(p,'1131,1303 1149,1293 1156,1305 1138,1315',None,True)
U=' data-unreached="1"'
wall('docks','726,914 715,919 685,867 705,855 723,887 748,873 730,841 749,830 780,883','wall-t8731d',extra=U)
wall('docks','964,737 1008,711 1019,731 987,749 1001,775 1033,756 1045,775 1001,801','wall-t5e6f9',extra=U)
wall('docks','811,1179 786,1195 797,1216 829,1198 843,1222 811,1241 822,1260 857,1240','wall-t50d77',extra=U)
add('room-443','wall-443','walls-hidden',B,D('939,877 945,873 911,812 869,836 856,814 845,820 858,842 856,843 891,903 931,881'),' data-sub-area="443"')
src=open('scratch/start.svg').read()
head=src[:src.index('</defs>')+7]
body='\n'.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(v)+'\n</g>' for a,v in out.items())
open('out/drawing.svg','w').write(head+'\n'+body+'\n</svg>\n')
