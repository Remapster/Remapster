import re,json
s=open('scratch/gen.py').read()
s=s.replace("'rm-f-paper rm-s-decoration','decorations',f'M{x},{y-k}","'rm-s-stair','decorations',f'M{x},{y-k}")
i=s.index("G['hall'].append(P('root.bark'");j=s.index("\n",s.index("G['hall'].append(P('root.crack'"))
s=s[:i]+'''G['hall'].append(P('root.trunk','rm-f-ink_deco','landmarks',"M1269,1149 Q1280,1144 1282,1130 Q1283,1122 1280,1116 L1271,1108 L1276,1103 L1285,1109 Q1289,1100 1299,1091 L1304,1095 L1309,1091 L1313,1098 L1320,1101 Q1310,1112 1309,1124 Q1309,1138 1326,1145 L1315,1146 L1307,1143 L1305,1156 L1299,1146 L1291,1150 L1285,1146 Z"))
G['hall'].append(P('root.bark','rm-f-ink','landmarks',"M1300,1098 Q1291,1108 1290,1120 Q1290,1132 1286,1141 Q1294,1132 1293,1121 Q1294,1109 1300,1098 Z M1309,1101 Q1299,1112 1299,1124 Q1299,1134 1302,1142 Q1304,1134 1302,1124 Q1303,1112 1309,1101 Z M1287,1112 Q1284,1117 1286,1124 Q1288,1118 1287,1112 Z"))
G['hall'].append(P('root.crack','rm-s-detail','decorations',"M1259,1128 L1246,1132 L1238,1145 L1222,1162"))
G['hall'].append(P('root.block','rm-f-paper rm-s-decoration','landmarks',"M1256,1154 L1266,1151 L1279,1173 L1277,1187 Z"))'''+s[j:]
open('scratch/gen.py','w').write(s)
