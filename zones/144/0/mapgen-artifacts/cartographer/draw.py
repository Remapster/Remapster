import json,re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
N=P("528,926 586,924 640,929 696,929 735,938 794,936 850,926 879,903")
A=P("879,903 891,865 905,840 930,814 960,810 1000,769 1042,765 1092,760 1136,765 1180,771 1222,782 1290,768 1338,760 1380,782")
E=P("1380,782 1409,824 1432,835 1467,876 1466,906 1500,973 1496,1058 1506,1128 1499,1174 1464,1208 1446,1218 1391,1278 1345,1304")
S=P("1345,1304 1282,1299 1232,1308 1200,1318 1144,1327 1094,1331 1060,1318 1035,1320 986,1302")
W=P("986,1302 958,1262 932,1226 913,1163 877,1133")
C=P("877,1133 800,1127 721,1117 690,1124 600,1121 528,1121")
R=[P("1016,900 1053,888 1068,930 1057,945 1030,943 1017,924"),
P("1255,900 1312,886 1318,903 1339,932 1305,949 1267,967 1254,943"),
P("987,1128 1010,1118 1049,1123 1057,1179 1033,1193 1009,1199 998,1165"),
P("1243,1141 1263,1127 1289,1124 1303,1163 1259,1181 1243,1170 1249,1160")]
d=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
ring=N+A[1:]+E[1:]+S[1:]+W[1:]+C[1:]
floor=d(ring,' Z')+' '+' '.join(d(r[::-1],' Z') for r in R)
w=lambda i,p,z='':f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p,z)}"/>'
f=lambda i,l,x:f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" d="{x}"/>'
body='\n'.join(['<g id="shrine-cave" data-name="Shrine cave">',
f('floor-1','floor-L0',floor),
w('wall-t02aaa',N),w('wall-ta54f7',A),w('wall-1',E),w('wall-t08fe2',S),w('wall-2',W),w('wall-t2986d',C),
*[w(f'wall-{i+3}',r,' Z') for i,r in enumerate(R)],'</g>',
'<g id="way-to-palborough" data-name="Way to Palborough Mines">',
f('floor-2','context',d(P("528,926 490,923 448,921 448,1138 482,1124 528,1121"),' Z')),'</g>'])
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',body+'\n</svg>'))
json.dump([
{"id":"fence","for":["decorator","reviewer"],"text":"A tall plank fence with posts and lanterns stands round the hall inside the rock, and along both sides of the way in (x 640 to 890). People cannot get behind it. The drawn wall is the rock rim; the strip between fence and rock is left as plain floor, as the brief asks. The fence needs its own line or posts from the decorator, or the strip looks walkable.","applies_to":{"box":[632,784,1424,1292]}},
{"id":"dark-disc","for":["decorator","reviewer"],"text":"The dark stone disc, about 0.5 yalm high, is left as plain floor without a line. It is the landmark of the hall: centre about 1159,1033, radius about 98 px. It is no hole and no water.","applies_to":{"box":[1060,934,1258,1132]}},
{"id":"four-rocks","for":["decorator","reviewer"],"text":"Four free rocks, 0.6 to 1 yalm high with steep sides, are drawn closed with bare paper inside (W-08, F-05). The floor data runs over their tops, and in the height map the low edges of three of them (not the south-west one) are under half a yalm, so people may be able to step onto those. Not tried in the game.","applies_to":{"box":[987,886,1339,1199]}},
{"id":"way-past-exit","for":["decorator","reviewer"],"text":"Past the exit to Palborough Mines the floor goes on for 80 px and then stops on purpose. The bend to the south-west and the tunnel in the north-west belong to the way on and are left out, with their traced lines. Low steps down begin at about x 430 to 485.","applies_to":{"box":[0,512,528,1504]}}],
open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Waughroon Shrine, map 144/0, round r0

First drawing. There were no remarks and no findings.

- The rim follows the foot of the rock in the height map. Four traced lines were kept and lengthened; the east and south-west sides are new.
- The other ten traced lines are left out: they lie on the way to Palborough Mines or in the separate tunnel in the north-west.
- The wall is open at the exit to Palborough Mines, with 80 px of floor past it.
- The four rocks round the disc are closed outlines with bare paper inside.
- The strip behind the plank fence is floor, and the fence is left to the decorator. The dark disc is plain floor here and is the decorator's landmark.

Unsure:

- Whether people can step onto three of the four rocks. The floor data has their tops as floor, and some edges are under half a yalm.
- The brief lists a way to 144/101 at (1159, 1034), on the disc, set by hand. No opening is drawn for it, as nothing in the rock leads on there.
''')
