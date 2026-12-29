import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# crossing, row 7 (floor and wall together)
rep("L1364,1041 L1370,1049 L1370,1055 L1365,1064 L1371,1067 L1367,1074 L1370,1080 L1366,1081 L1360,1076 L1351,1081",
    "L1364,1040 L1368,1050 L1369,1062 L1373,1069 L1368,1076 L1367,1082 L1360,1084 L1351,1081",2)
rep("L1382,1058 L1390,1065 L1385,1070 L1384,1080 L1388,1085 L1386,1090 L1368,1096 L1354,1093",
    "L1383,1057 L1388,1068 L1383,1075 L1382,1082 L1376,1090 L1375,1097 L1369,1102 L1363,1099 L1354,1093",2)
# middle chamber: rock spur between loft and tunnel; floor pocket beside the ramp
rep("L1225,1086 L1233,1092 L1242,1084","L1225,1086 L1229,1098 L1233,1092 L1242,1084",2)
rep("L1251,1129 L1248,1117 Z","L1251,1129 L1248,1117 L1251,1109 L1246,1105 Z",2)
# boulders gone: outlines and floor holes
for i in "91f9d 883f2 579b9 c6712 c00ee".split():
    m=re.search(r'<path id="wall-t%s"[^>]* d="([^"]+)"/>\n'%i,s); d=m[1]
    s=s.replace(m[0],''); rep(" "+d,"",1)
s=re.sub(r'<path id="ledge-1"[^>]*/>\n','',s)
def el(id,layer,cls,d): return f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>\n'
B,N='rm-s-wall_built','rm-s-wall'
mid=(el('floor-5','floor-L1','rm-f-floor_built','M1206,1088 L1207,1087 L1221,1089 L1225,1086 L1229,1098 L1227,1104 L1204,1097 Z')
+el('floor-6','floor-L1','rm-f-floor_field','M1229,1098 L1233,1092 L1238,1102 L1240,1106 L1238,1106 L1231,1109 L1228,1111 L1227,1104 Z')
+el('floor-7','floor-L1','rm-f-floor_built','M1227,1104 L1224,1107 L1219,1108 L1217,1112 L1218,1116 L1222,1118 L1226,1115 L1228,1111 Z')
+el('floor-8','floor-L1','rm-f-floor_built','M1231,1109 L1238,1106 L1244,1123 L1237,1126 Z')
+el('ledge-t3ee6a','walls',B,'M1206,1088 L1204,1097 L1227,1104')
+el('ledge-t0e7dd','walls',B,'M1227,1104 L1224,1107 L1219,1108 L1217,1112 L1218,1116 L1222,1118 L1226,1115 L1228,1111')
+el('ledge-1','walls',N,'M1228,1111 L1231,1109')
+el('ledge-2','walls',B,'M1231,1109 L1236,1124')
+el('ledge-3','walls',B,'M1240,1106 L1238,1106 L1243,1121')
+el('wall-1','walls-hidden',N,'M1229,1098 L1235,1099 L1236,1103 L1240,1106'))
def put(g,x):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+x,s); assert n==1
put('middle-chamber',mid)
put('west-chamber',el('ledge-t77362','walls',B,'M848,1124 L862,1110'))
put('north-chamber',el('ledge-t87a39','walls',B,'M1229,934 L1216,945 L1222,959'))
put('south-east-chamber',el('ledge-t8d134','walls',B,'M1324,1251 L1316,1264')+el('ledge-t05a21','walls',B,'M1343,1267 L1335,1281'))
open(p,'w').write(s)
