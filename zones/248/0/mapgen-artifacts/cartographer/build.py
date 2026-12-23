import re
P='out/drawing.svg'; s=open(P).read()
head=s[:s.index('</defs>')+7]
G={}; names={}
def grp(i,n): G[i]=[];names[i]=n
for i,n in [('gate-road','Gate Road'),('upper-street','Upper Street'),('mayors-yard',"Mayor's Yard"),('inn-yard','Inn Yard'),('guild-terraces','Guild Terraces'),('guild-houses','Guild Houses'),('harbour','Harbour'),('hills','Hills')]: grp(i,n)
for r in (480,481,482,484): grp(f'room-{r}',f'Room {r}')
n={}
def d(p,c=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if c else '')
def pts(t): return [tuple(map(int,a.split(','))) for a in t.split()]
def add(g,layer,cls,p,id=None,close=False,extra=''):
    k={'context':'floor','interiors':'floor'}.get(layer,'floor' if layer.startswith('floor') else 'wall')
    if not id: n[k]=n.get(k,0)+1; id=f'{k}-{n[k]}'
    G[g].append(f'<path id="{id}" data-layer="{layer}" class="{cls}"{extra} d="{d(p,close)}"/>')
W='rm-s-wall';B='rm-s-wall_built';F='rm-f-floor_field';FB='rm-f-floor_built'
roadW=pts('1060,818 1061,855 1057,872 1049,885 1049,906 1045,913 1045,936 1053,953 1070,972')
stairW=pts('1070,972 1074,990 1072,1000 1073,1030 1070,1041 1056,1055 1040,1061 957,1061 943,1065 921,1087 915,1097 914,1108 908,1113')
mayN=pts('908,1113 872,1114 843,1114 832,1103 819,1101 811,1095 803,1092 797,1099 797,1114 794,1127 784,1139 778,1149 775,1167 787,1181 806,1197 826,1214 842,1231')
mayE=pts('842,1231 853,1219 885,1189 903,1169 909,1160 909,1145 904,1140 876,1139')
harW=pts('842,1231 839,1236 826,1248 824,1258 831,1267 831,1281 833,1295 836,1310')
roadE=pts('1104,818 1103,846 1105,858 1115,867 1138,867 1146,875 1147,909 1145,922 1148,930 1148,942 1139,960 1128,969 1105,977')
palm=pts('1105,977 1102,1014 1103,1024 1106,1031 1113,1036 1139,1036')
innW=pts('1139,1036 1149,1047 1156,1056 1157,1075 1157,1138 1161,1144 1172,1147 1204,1149')
innN=pts('1139,1036 1145,1028 1149,1018 1199,1016 1242,1019 1253,1038 1257,1050 1258,1082 1250,1104 1250,1116 1255,1135 1255,1154 1242,1170 1229,1178 1205,1179 1159,1180')
harE=pts('1159,1180 1158,1208 1164,1223 1160,1241 1159,1249 1166,1270 1166,1300 1171,1313 1175,1326')
coW=pts('512,1381 540,1386 586,1382 626,1386 661,1386 691,1383 718,1386 755,1382 768,1380 794,1361 818,1344 827,1332 836,1310')
qu=pts('836,1310 840,1307 851,1306 865,1300 891,1276 909,1257 915,1255 998,1256 1015,1253 1023,1249 1030,1228 1037,1227 1053,1231 1060,1238 1063,1254 1060,1267 1060,1293 1065,1310 1076,1317')
quE=pts('1088,1318 1107,1322 1169,1322 1175,1326')
coE=pts('1175,1326 1193,1346 1216,1353 1230,1349 1254,1337 1267,1340 1293,1340 1331,1337 1357,1350 1370,1350 1395,1342 1421,1342 1459,1340 1498,1346 1536,1342')
# floor: one shape for the town, one for the gate road
road=roadW+[(1072,981),(1104,981)]+roadE[::-1]
town=[(1070,972)]+stairW[1:]+mayN[1:]+harW[1:]+qu[1:]+quE+harE[::-1][1:]+innN[::-1][1:]+palm[::-1][1:]
add('gate-road','floor-L0',F,roadW+roadE[::-1],close=True)
add('upper-street','floor-L0',F,town,close=True)
add('harbour','floor-L0',FB,pts('1076,1315 1088,1315 1088,1343 1076,1343'),close=True)
add('gate-road','context',F,pts('1060,818 1062,771 1060,736 1103,736 1105,768 1104,818'),close=True)
add('harbour','context',FB,pts('1076,1343 1088,1343 1088,1382 1076,1382'),close=True)
for g,p,i in [('gate-road',roadW,'t3af7f'),('upper-street',stairW+mayN[1:],'t1f0c6'),('mayors-yard',mayE,'t62804'),('harbour',harW,'t8fa00'),
 ('gate-road',roadE,'t83e70'),('gate-road',palm,None),('inn-yard',innW,'t19d42'),('inn-yard',innN,'t79bae'),('harbour',harE,'t744aa'),
 ('harbour',coW+qu[1:],'t69864'),('harbour',quE+coE[1:],None)]:
    add(g,'walls',W,p,i and 'wall-'+i)
# gate fence
add('gate-road','walls',B,pts('1049,885 1072,885')); add('gate-road','walls',B,pts('1089,885 1099,885'))
# cliff tops
add('hills','walls',W,pts('803,1092 816,1078 830,1072 872,1071 882,1061 912,1060 922,1048 936,1036 956,1032 1008,1033 1036,1029 1054,1020 1056,1008 1048,994 1034,982 1022,962 1021,920 1026,906 1034,896 1030,870 1031,830 1032,818'))
THIN=[pts('1032,818 1034,800 1037,768 1038,736'),pts('1133,736 1133,768 1132,784 1128,800 1127,818')]
add('hills','walls',W,pts('1127,818 1127,822 1134,840 1147,846 1162,855 1164,880 1161,900 1162,950 1168,976 1186,992 1200,996 1240,999 1254,1012 1257,1050'))
# guild terraces
add('guild-terraces','walls',W,pts('934,1112 936,1103 945,1091 954,1088 995,1089 1003,1093 1009,1103 1010,1122'),'ledge-t8ba81')
add('guild-terraces','walls',W,pts('1037,1122 1037,1108 1039,1100 1048,1087 1073,1083 1087,1073 1100,1069 1113,1072 1124,1084 1128,1112'),'ledge-t255ad')
add('guild-terraces','walls',W,pts('934,1140 935,1172 940,1183 948,1190 957,1191'),'ledge-t72a3b')
add('guild-terraces','walls-hidden',W,pts('957,1191 998,1190'))
add('guild-terraces','walls',W,pts('998,1190 1004,1186 1008,1177 1011,1140'),'ledge-t22f32')
add('guild-terraces','walls',W,pts('1042,1140 1038,1176 1045,1187 1054,1191'),'ledge-t05066')
add('guild-terraces','walls-hidden',W,pts('1054,1191 1092,1191'))
add('guild-terraces','walls',W,pts('1092,1191 1112,1190 1122,1195 1127,1204 1128,1215'),'ledge-t7237c')
# lower quay
add('harbour','walls',W,pts('911,1214 922,1222 936,1227 1022,1228 1030,1228'),'ledge-ta176c')
add('harbour','walls',W,pts('898,1231 900,1239 895,1247 884,1255 871,1252'))
add('harbour','walls',W,pts('855,1266 860,1274 855,1280 831,1281'))
add('harbour','walls',B,pts('1076,1317 1076,1343'),'wall-t5b995'); add('harbour','walls',B,pts('1088,1318 1088,1343'))
# guild house roofs: upper level
m=lambda p:[(2050-x-0,y) for x,y in p]   # mirror: 957<->1093, 1003<->1047
roof=pts('957,1096 998,1096 998,1108 1003,1108 1003,1147 998,1147 998,1187 996,1194 992,1200 985,1204 978,1205 971,1204 964,1200 959,1194 957,1187')
E=[pts('957,1124 957,1108 985,1108'),pts('957,1096 998,1096 998,1108 1003,1108 1003,1121'),
   pts('1003,1134 1003,1147 998,1147 998,1187 996,1194 992,1200 985,1204 978,1205 971,1204 964,1200 959,1194 957,1187 957,1132')]
G1='guild-houses'
add(G1,'floor-L1',FB,roof,close=True); add(G1,'floor-L1',FB,m(roof),close=True)
add(G1,'floor-L1',FB,pts('1003,1121 1047,1121 1047,1134 1003,1134'),close=True)
for p in E: add(G1,'walls',B,p); add(G1,'walls',B,m(p))
add(G1,'walls',B,pts('1003,1121 1047,1121')); add(G1,'walls',B,pts('1003,1134 1047,1134'))
for r,p in {480:'962,1124 962,1112 993,1112 993,1185 962,1185 962,1132',481:'1088,1124 1088,1112 1057,1112 1057,1185 1088,1185 1088,1132',
 482:'1222,1131 1236,1131 1236,1084 1198,1084 1198,1093 1161,1093 1161,1131 1214,1131',
 484:'829,1143 819,1133 794,1158 847,1211 873,1186 835,1149'}.items():
    add(f'room-{r}','interiors','rm-s-detail',pts(p),extra=f' data-sub-area="{r}"')
for p in THIN: add('hills','walls','rm-s-detail',p)
o=head+'\n'
for g in G: o+=f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(G[g])+'\n</g>\n'
open(P,'w').write(o+'</svg>\n')
