import subprocess,re
def add(area,el):
    r=subprocess.run(['./mgpy','svgq.py','add',area,el],capture_output=True,text=True)
    if r.returncode or 'rror' in r.stdout+r.stderr: print(area,el[:60],r.stdout,r.stderr)
P='class="rm-f-pond" data-layer="water"'
# pools: under the floor at both ends, up to the wall lines at the sides
add('middle-cave',f'<path id="water.pool-west" {P} d="M943,1055 L950,1049 L957,1047 L968,1046 L968,1064 L950,1066 L943,1070 Z"/>')
add('south-round-cave',f'<path id="water.pool-south" {P} d="M1107,1007 L1120,1006 L1127,1014 L1129,1022 L1129,1031 L1111,1031 L1110,1013 Z"/>')
add('east-loop',f'<path id="water.pool-east" {P} d="M1209,983 L1217,983 L1223,985 L1223,1002 L1212,1001 L1209,998 Z"/>')
# bone huts: centre, radius
for area,i,x,y in [('north-cave','north',1086,511),('northwest-tunnel','northwest',820,779),('northeast-cave','northeast',1232,707),('west-tunnel','west',733,1051),('south-round-cave','south',1077,1076)]:
    add(area,f'<circle id="hut.{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="{x}" cy="{y}" r="6"/>')
    add(area,f'<circle id="hut.{i}.mouth" class="rm-f-ink_deco" data-layer="landmarks" cx="{x}" cy="{y}" r="2"/>')
# scallops
S='class="rm-f-paper rm-s-decoration" data-layer="decorations"'
L='class="rm-s-decoration" data-layer="decorations"'
add('east-hall',f'<path id="shell.east" {S} d="M1160,962 L1168,965 L1174,976 Q1173,982 1168,981 Q1164,985 1160,982 Q1156,985 1152,982 Q1147,983 1145,976 L1152,965 Z"/>')
add('east-hall',f'<path id="shell.east.ribs" {L} d="M1160,962 L1152,982 M1160,962 L1160,982 M1160,962 L1168,981"/>')
add('southeast-hall',f'<path id="shell.southeast" {S} d="M1161,1149 L1152,1144 L1141,1147 Q1138,1152 1142,1155 Q1140,1161 1146,1162 Q1149,1167 1153,1165 Q1157,1169 1160,1165 L1163,1155 Z"/>')
add('southeast-hall',f'<path id="shell.southeast.ribs" {L} d="M1161,1149 L1142,1155 M1161,1149 L1146,1162 M1161,1149 L1153,1165"/>')
add('east-tunnel',f'<path id="shell.northeast" {S} d="M1187,865 L1194,866 L1200,869 Q1200,874 1195,874 Q1195,880 1190,879 Q1189,884 1185,883 Q1181,886 1179,882 L1182,872 Z"/>')
add('east-tunnel',f'<path id="shell.northeast.ribs" {L} d="M1187,865 L1195,874 M1187,865 L1190,879 M1187,865 L1185,883"/>')
E='class="rm-s-water_edge" data-layer="decorations"'
add('middle-cave',f'<path id="water.pool-west.edge" {E} d="M944,1068 L944,1066 L948,1052 L948,1051 M968,1048 L967,1050 L963,1063"/>')
add('south-round-cave',f'<path id="water.pool-south.edge" {E} d="M1109,1008 L1110,1008 L1124,1012 M1128,1027 L1122,1029 L1114,1030 L1112,1030"/>')
add('east-loop',f'<path id="water.pool-east.edge" {E} d="M1213,1000 L1213,999 L1210,992 L1210,985 M1219,985 L1222,989 L1222,996 L1221,1000"/>')
# pits
from shapely.geometry import Polygon
d=open('drawing.svg').read()
def pit(area,i,pts):
    p=Polygon(pts).buffer(-1.4,join_style=2)
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
    q=p.simplify(.2)
    c=[]
    for x,y in list(q.exterior.coords)[:-1]:
        c.append((round(x*2)/2,round(y*2)/2))
    add(area,f'<path id="pit.{i}" class="rm-f-ink_deco" data-layer="decorations" d="M'+' L'.join(f'{x},{y}' for x,y in c)+' Z"/>')
for m in re.finditer(r'<g id="([^"]+)".*?</g>',d,re.S):
    for l in re.finditer(r'<path id="(ledge-[^"]+)"[^>]*? d="M([^"]+) Z"',m[0]):
        pit(m[1],l[1][6:],[tuple(map(float,t.split(','))) for t in l[2].split(' L')])
pit('north-hall','mouth-north',[(990,605),(989,622),(979,619),(982,602)])
pit('northeast-cave','mouth-east',[(1249,739),(1251,722),(1261,725),(1259,742)])
