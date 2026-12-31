import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# rim, clockwise from the west side; (id, class, points)
B,N='rm-s-wall_built','rm-s-wall'
segs=[
('low-terrace','wall-tc71f9',B,'603,1354 603,1205 605,1193 609,1179 616,1165 626,1154 637,1144 651,1137 665,1133 680,1131 706,1131 706,1093 782,1093 782,1131 823,1131 859,1095'),
('middle-terrace','wall-t9a840',B,'859,1095 859,906'),
('middle-terrace','wall-t25c29',B,'859,906 867,902 873,896 885,895'),
('middle-terrace','wall-te201c',B,'885,895 885,1003 962,1003 962,965 1038,965 1038,1003 1079,1003 1115,967'),
('high-terrace','wall-te84f5',B,'1115,967 1115,806'),
('high-terrace','auto-n',B,'1115,806 1123,804 1132,794 1141,792'),
('high-terrace','wall-t67efb',B,'1141,792 1141,875 1218,875 1218,837 1294,837 1294,875'),
('high-terrace','wall-t4d0da',B,'1294,875 1320,875 1335,877 1349,881 1363,888 1374,898 1384,909 1391,923 1395,937 1397,954 1397,971'),
('high-terrace','wall-te1640',N,'1397,971 1394,978 1387,984 1384,990 1377,997 1374,1004 1371,1016 1362,1019 1358,1026 1345,1029'),
('high-terrace','wall-t1e6ff',B,'1345,1029 1294,1029 1294,1067 1218,1067 1218,1029 1179,1029 1141,1067'),
('middle-terrace','wall-t5816f',B,'1141,1067 1141,1254'),
('middle-terrace','wall-t0695f',B,'1141,1254 1134,1257 1127,1264 1115,1265'),
('middle-terrace','wall-t0fed5',B,'1115,1265 1115,1157 1038,1157 1038,1195 962,1195 962,1157 923,1157 885,1195'),
('low-terrace','wall-t64146',B,'885,1195 885,1227'),
('low-terrace','wall-t24bf8',N,'885,1227 882,1234 872,1240 859,1240 846,1246 840,1253 842,1266 836,1280 833,1285'),
('low-terrace','wall-t208bf',B,'833,1285 776,1285'),
('low-terrace','wall-t683db',N,'776,1285 770,1282 763,1283 744,1278 738,1280 731,1278 725,1282 718,1282 708,1284 702,1285'),
('low-terrace','wall-t6ab4b',B,'702,1285 629,1285 629,1367'),
('low-terrace','wall-t88999',B,'629,1367 622,1367 613,1357 603,1354'),
]
rim=[]
for _,i,_,s in segs:
    p=P(s)
    assert not rim or rim[-1]==p[0],i
    rim+=p if not rim else p[1:]
assert rim[0]==rim[-1]; rim=rim[:-1]
basin=P('975,1042 1025,1042 1038,1055 1038,1105 1025,1118 975,1118 962,1105 962,1055')
pat={
('low-terrace','floor-2'):'688,1169 697,1163 707,1157 708,1146 718,1134 731,1137 744,1132 749,1124 757,1121 769,1132 769,1138 777,1145 793,1159 796,1170 790,1182 782,1183 770,1189 766,1196 744,1205 738,1195 731,1192 722,1195 712,1195 705,1185 693,1182',
('low-terrace','floor-3'):'708,1284 718,1278 719,1272 731,1266 738,1272 758,1270 770,1276 776,1285 770,1282 763,1283 744,1278 738,1280 731,1278 725,1282 718,1282',
('low-terrace','floor-4'):'885,1227 873,1218 859,1221 834,1224 821,1221 827,1234 823,1246 821,1259 825,1273 833,1285 836,1280 842,1266 840,1253 846,1246 859,1240 872,1240 882,1234',
('high-terrace','floor-5'):'1269,985 1281,990 1282,996 1288,1003 1288,1015 1284,1029 1276,1041 1266,1041 1254,1034 1250,1028 1253,1019 1246,1016 1249,1004 1257,999',
('high-terrace','floor-6'):'1345,1029 1337,1016 1333,1003 1327,996 1328,987 1332,978 1330,971 1333,964 1347,958 1359,960 1372,965 1384,961 1391,965 1397,971 1394,978 1387,984 1384,990 1377,997 1374,1004 1371,1016 1362,1019 1358,1026'}
d=lambda p,z=True:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
g={k:[] for k in('arena','low-terrace','middle-terrace','high-terrace')}
# one floor, the basin cut out; the earth lies on it
g['arena'].append(f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(rim)} {d(basin)}"/>')
for (a,i),s in pat.items(): g[a].append(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(P(s))}"/>')
g['middle-terrace'].append(f'<path id="wall-1" class="{B}" data-layer="walls" d="{d(basin)}"/>')
for a,i,c,s in segs:
    i='wall-2' if i=='auto-n' else i
    g[a].append(f'<path id="{i}" class="{c}" data-layer="walls" d="{d(P(s),False)}"/>')
nm={'arena':'Arena','low-terrace':'Low terrace','middle-terrace':'Middle terrace','high-terrace':'High terrace'}
src=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
for k,v in g.items(): src+=f'<g id="{k}" data-name="{nm[k]}">\n'+'\n'.join(v)+'\n</g>\n'
open('out/drawing.svg','w').write(src+'</svg>\n')
