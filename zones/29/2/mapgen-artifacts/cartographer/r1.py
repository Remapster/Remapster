import re,json
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(r'id="'+i+r'"[^>]* d="([^"]+)',s)[1]
def put(i,d):
    global s
    s,n=re.subn(r'(id="'+i+r'"[^>]* d=")[^"]+',lambda m:m[1]+d,s); assert n==1,i
mk=lambda t,z='':'M'+' L'.join(t.split())+z
d17=get('wall-17'); assert d17.startswith('M1519,1402 L1514,1396')
d17='M'+d17[len('M1519,1402 L'):]
a,b=d17.split(' L948,1258 ')
put('wall-17',a+' L'+' L'.join('''949,1258 944,1264 941,1272 936,1277 929,1277 922,1273 915,1276 912,1282 915,1289 918,1295 911,1298 903,1300 896,1302 888,1307 881,1313 879,1320 883,1328 890,1333 897,1333 903,1329 911,1333 918,1338 919,1343 913,1348 915,1356 912,1363 905,1368 896,1370 885,1373 877,1370 868,1369 860,1370 853,1373 846,1379 841,1385 836,1390'''.split()))
d22=get('wall-22'); assert d22.startswith('M1476,1397 L') and d22.endswith(' L972,1244')
put('wall-22','M'+d22[len('M1476,1397 L'):-len(' L972,1244')]+' L'+' L'.join('972,1247 978,1252 980,1257 977,1263 974,1269 967,1271 960,1270 955,1274 951,1281 947,1289 951,1295 958,1301 961,1309 960,1318 962,1327 962,1335'.split()))
put('wall-27',mk('''1042,1356 1041,1347 1036,1342 1032,1334 1025,1330 1017,1330 1012,1324 1010,1316 1013,1309 1014,1301 1010,1293 1008,1285 1009,1276 1013,1269 1021,1266 1028,1269 1034,1273 1042,1272 1050,1269 1056,1263 1062,1263 1068,1269 1072,1276 1071,1284 1073,1291 1080,1297 1088,1301 1096,1299 1102,1303 1105,1310 1107,1318'''))
put('wall-19',mk('''1070,1107 1073,1102 1079,1100 1086,1103 1094,1102 1100,1099 1107,1101 1116,1103 1125,1102 1131,1099 1135,1094 1133,1087 1135,1080 1134,1075 1138,1071 1145,1070 1152,1072 1160,1069 1167,1071 1171,1076 1170,1084 1172,1092 1173,1100 1170,1108 1172,1116 1170,1124 1172,1130 1168,1135 1160,1137 1153,1135 1146,1139 1140,1140 1138,1146 1139,1153 1136,1160 1137,1165 1131,1169 1123,1167 1115,1169 1109,1168 1106,1162 1107,1155 1104,1148 1103,1142 1097,1139 1089,1140 1081,1138 1074,1135 1069,1129 1071,1121 1069,1114''',' Z'))
put('wall-20',mk('''1076,1120 1078,1127 1083,1131 1090,1132 1098,1133 1106,1135 1110,1141 1111,1148 1113,1155 1116,1160 1123,1161 1130,1159 1132,1152 1131,1145 1134,1138 1139,1133 1147,1132 1155,1129 1162,1128 1165,1122 1164,1114 1163,1107 1166,1098 1164,1090 1165,1083 1161,1078 1154,1079 1147,1078 1142,1081 1141,1088 1143,1095 1139,1102 1132,1107 1124,1110 1115,1108 1107,1110 1101,1108 1095,1109 1087,1109 1080,1108 1077,1113''',' Z'))
# platform: laid floor, and the rim along it a built wall
put('wall-2',mk('445,1330 449,1330 449,1326 454,1325 458,1320 463,1319 468,1305 468,1299 466,1295 461,1293 447,1295 441,1297 440,1302 433,1308 432,1315 423,1316 421,1320 422,1330 425,1330'))
nf=max(map(int,re.findall(r'id="floor-(\d+)"',s)))+1; nw=max(map(int,re.findall(r'id="wall-(\d+)"',s)))+1
m=re.search(r'<path id="floor-2"[^>]*/>\n',s)
s=s[:m.end()]+f'<path id="floor-{nf}" class="rm-f-floor_built" data-layer="floor-L0" d="M425,1319 L436,1319 L437,1321 L445,1321 L445,1330 L425,1330 Z"/>\n'+s[m.end():]
m=re.search(r'<path id="wall-2"[^>]*/>\n',s)
s=s[:m.end()]+f'<path id="wall-{nw}" class="rm-s-wall_built" data-layer="walls" d="M425,1330 L445,1330"/>\n'+s[m.end():]
open(p,'w').write(s); print(nf,nw)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='south-lines': e['text']="South of y 1248 the geometry of this map is cut off. The coast south-west of 946,1244, the hill line from 970,1240 to 962,1335 and the open line round 1050,1300 follow the game map alone there. The other open line ends in the south (at 1263,1244, 1328,1244, 1478,1399 and 1514,1396) stop at the cut."
    if e['id']=='stone-platform': e['text']="The geomagnetic fount stands on a small paved platform at the south edge of the island: laid floor with a straight built edge. That edge is set 2 px out so that the marker lies on floor. The platform's rise of about 1 yalm has no ledge, as people walk on from its level east end and the walkable floor goes on over the kerb."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"wall-22 goes on along the game map's line past the cut to 962,1335 and tapers there, at least 10 px clear of wall-17. The handoff south-lines says so now.","changed":["wall-22"]},
{"id":"F001","reply":"fixed","text":"Both lines have soft bends in every leg and rounder corners, after the rock band in the height map. They stay closed and in place.","changed":["wall-19","wall-20"]},
{"id":"F003","reply":"fixed","text":"Both lines redrawn over the game map with its small bays and more points. The course and the tapered ends stay.","changed":["wall-17","wall-27"]},
{"id":"F004","reply":"fixed","text":"The last point of each is gone: wall-17 ends at 1514,1396 and wall-22 at 1478,1399.","changed":["wall-17","wall-22"]},
{"id":"F005","reply":"fixed","text":f"The platform is laid floor now, floor-{nf} on top of floor-2, and the rim along it is a straight built wall, wall-{nw}. No ledge: the kerb measures about 1 yalm (the height map steps by 0.7), the east end is level and the walkable floor goes on across it.","changed":[f"floor-{nf}",f"wall-{nw}","wall-2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Report, map 29/2, round r0\n\nThere were no remarks and no findings.","# Report, map 29/2, round r1\n\nThere were no remarks. The five findings F001 to F005 are fixed; `replies.json` says how.")
r=r.replace("the south-west coast below y 1248 and one open line","the south-west coast below y 1248, the hill line beside it down to 962,1335, and one open line")
r=r.replace("- **Notches**","- **Stone platform**: the paved spot at the geomagnetic fount is laid floor with a straight edge and no ledge.\n- **Notches**")
open('out/report.md','w').write(r)
