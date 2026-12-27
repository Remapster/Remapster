import re
p='out/drawing.svg'
s=open(p).read()
s=s[:s.index('</defs>')+7]
R='55,55 0'
FL='rm-f-floor_field'
E=[(1167,-6),(1174,-8),(1180,-10),(1181,-17),(1190,-19),(1198,-17),(1199,-10),(1206,-9),(1209,0),(1206,9),(1199,10),(1198,17),(1190,19),(1181,17),(1180,10),(1174,8),(1167,6)]
def rooms_e(c): return ' '.join(f'L{x},{c+d}' for x,d in E[1:])
def rooms_w(c): return ' '.join(f'L{2048-x},{c-d}' for x,d in E[1:])
seq=[
('south-stairs','911,1216','L911,1238 L914,1251 L919,1261 L930,1264 L960,1266 L988,1264 L1001,1258 L1007,1246 L1007,1232 L1009,1216'),
('south-hall','1009,1216',f'L1008,1194 L1011,1173 L1008,1152 L1009,1135 L1018,1121 L1037,1109 A{R} 0 1 1043,1056 L1036,1039'),
('corridors','1036,1039','L1020,1040 L1003,1037 L982,1040 L961,1037 L940,1040 L923,1040 L912,1050 L912,1068 L909,1088 L912,1108 L911,1123 L904,1132 L896,1135 L888,1132 L880,1122 L880,1106 L883,1088 L880,1074 L881,1062'),
('small-rooms','881,1062',rooms_w(1056)),
('corridors','881,1050','L880,1036 L882,1024 L880,1011 L881,998'),
('small-rooms','881,998',rooms_w(992)),
('corridors','881,986','L880,972 L883,960 L880,939 L883,917 L880,898 L881,879'),
('north-west-hall','881,879',f'L890,865 L909,853 A{R} 1 1 1005,864 L1012,881'),
('corridors','1012,881','L1028,880 L1045,883 L1066,880 L1087,883 L1108,880 L1125,880 L1136,870 L1136,850 L1142,832'),
('north-east-hall','1142,832',f'L1142,821 L1131,819 A{R} 1 1 1173,819 L1162,821 L1162,832'),
('corridors','1162,832','L1168,845 L1167,858'),
('small-rooms','1167,858',rooms_e(864)),
('corridors','1167,870','L1168,884 L1166,896 L1168,909 L1167,922'),
('small-rooms','1167,922',rooms_e(928)),
('corridors','1167,934','L1168,948 L1165,960 L1168,981 L1165,1003 L1168,1022 L1167,1041'),
('south-hall','1167,1041',f'L1158,1055 L1139,1067 A{R} 0 1 1048,1126 L1039,1140 L1040,1152 L1037,1173 L1040,1194 L1039,1216'),
('south-stairs','1039,1216','L1040,1232 L1041,1252 L1040,1267 L1031,1280 L1018,1291 L1003,1296 L960,1293 L916,1297 L903,1291 L889,1279 L880,1268 L879,1254 L881,1236 L881,1216'),
]
inner=[('north-west-hall','911,884',f'L920,870 A{R} 0 0 978,884 L988,902 L1000,911'),
('corridors','1000,911','L1022,912 L1045,909 L1066,912 L1087,909 L1108,912 L1124,911 L1136,922 L1136,940 L1139,960 L1136,981 L1139,1003 L1136,1022 L1137,1036'),
('south-hall','1137,1036',f'L1128,1050 A{R} 0 0 1070,1036 L1060,1018 L1048,1009'),
('corridors','1048,1009','L1026,1008 L1003,1011 L982,1008 L961,1011 L940,1008 L924,1009 L912,998 L912,980 L909,960 L912,939 L909,917 L912,898 L911,884')]
jambs=[]
names={'corridors':'Corridors','north-west-hall':'North-west hall','north-east-hall':'North-east hall','south-hall':'South-east hall','small-rooms':'Small rooms','south-stairs':'South stairs'}
g={k:[] for k in names}
floor='M911,1216 '+' '.join(x[2] for x in seq)+' Z M911,884 '+' '.join(x[2] for x in inner)+' Z'
g['corridors'].append(f'<path id="floor-1" class="{FL}" fill-rule="evenodd" data-layer="floor-L0" d="{floor}"/>')
g['south-stairs'].append(f'<path id="floor-2" class="{FL}" data-layer="context" d="M881,1216 L881,1180 L911,1180 L911,1216 Z"/>')
g['north-east-hall'].append('<circle id="floor-3" class="rm-f-floor_built" data-layer="floor-L0" cx="1152" cy="768" r="35"/>')
n=1
for a,st,r in seq+inner+jambs:
    g[a].append(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="M{st} {r}"/>'); n+=1
for k,v in g.items(): s+=f'\n<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
