import re
p='out/drawing.svg'
s=open(p).read()
s=s[:s.index('</defs>')+7]
R='55,55 0'
FL='rm-f-floor_built'
def rooms_e(c): return f'L1167,{c-6} L1181,{c-6} L1181,{c-18} L1198,{c-18} L1198,{c-9} L1208,{c-9} L1208,{c+9} L1198,{c+9} L1198,{c+18} L1181,{c+18} L1181,{c+6} L1167,{c+6}'
def rooms_w(c): return f'L881,{c+6} L867,{c+6} L867,{c+18} L850,{c+18} L850,{c+9} L840,{c+9} L840,{c-9} L850,{c-9} L850,{c-18} L867,{c-18} L867,{c-6} L881,{c-6}'
# outer boundary, clockwise round the floor, in stretches: (group, name, start, rest)
O=[('south-stairs','881,1216',None)]
seq=[
('south-stairs','911,1216','L911,1248 L924,1264 L996,1264 L1009,1248 L1009,1216'),
('south-hall','1009,1216',f'L1009,1135 L1037,1109 A{R} 0 1 1043,1056 L1036,1039'),
('corridors','1036,1039','L923,1039 L911,1051 L911,1123 L903,1133 L889,1133 L881,1123 L881,1062'),
('small-rooms','881,1062',rooms_w(1056)[len('L881,1062 '):]),
('corridors','881,1050','L881,998'),
('small-rooms','881,998',rooms_w(992)[len('L881,998 '):]),
('corridors','881,986','L881,879'),
('north-west-hall','881,879',f'L909,853 A{R} 1 1 1005,864 L1012,881'),
('corridors','1012,881','L1123,881 L1137,867 L1137,832 L1143,832'),
('north-east-hall','1137,832',f'L1137,821 A{R} 1 1 1167,821 L1167,832'),
('corridors','1161,832','L1167,832 L1167,858'),
('small-rooms','1167,858',rooms_e(864)[len('L1167,858 '):]),
('corridors','1167,870','L1167,922'),
('small-rooms','1167,922',rooms_e(928)[len('L1167,922 '):]),
('corridors','1167,934','L1167,1041'),
('south-hall','1167,1041',f'L1139,1067 A{R} 0 1 1048,1126 L1039,1140 L1039,1216'),
('south-stairs','1039,1216','L1039,1270 L1015,1294 L907,1294 L881,1268 L881,1216'),
]
inner=[('north-west-hall','911,884',f'L920,870 A{R} 0 0 978,884 L998,911'),
('corridors','998,911','L1125,911 L1137,923 L1137,1036'),
('south-hall','1137,1036',f'L1128,1050 A{R} 0 0 1070,1036 L1050,1009'),
('corridors','1050,1009','L923,1009 L911,997 L911,884')]
jambs=[]
names={'corridors':'Corridors','north-west-hall':'North-west hall','north-east-hall':'North-east hall','south-hall':'South-east hall','small-rooms':'Small rooms','south-stairs':'South stairs'}
g={k:[] for k in names}
floor='M911,1216 '+' '.join(x[2] for x in seq).replace(' L1143,832','')+' Z M911,884 '+' '.join(x[2] for x in inner)+' Z'
g['corridors'].append(f'<path id="floor-1" class="{FL}" fill-rule="evenodd" data-layer="floor-L0" d="{floor}"/>')
g['south-stairs'].append(f'<path id="floor-2" class="{FL}" data-layer="context" d="M881,1216 L881,1180 L911,1180 L911,1216 Z"/>')
n=1
for a,st,r in seq+inner+jambs:
    g[a].append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M{st} {r}"/>'); n+=1
for k,v in g.items(): s+=f'\n<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
