import json
s=open('scratch/draw.py').read()
for a,b in [("980,1302 972,1302 960,1300 945,1300","980,1302 975,1301 971,1298 971,1294 969,1290 966,1287 962,1291 954,1292 954,1300 945,1300"),
("1007,1122 1010,1124 1013,1129 1018,1133 1026,1132 1034,1135","1007,1122 1009,1126 1010,1131 1010,1136 1017,1133 1024,1136 1026,1133 1034,1135"),
("1077,1304 1077,1313 1078,1325 1081,1329","1077,1304 1076,1310 1071,1309 1069,1316 1071,1324 1077,1326 1081,1329"),
("1198,1180 1203,1187 1203,1196 1203,1205","1198,1180 1200,1185 1196,1186 1190,1193 1196,1195 1200,1202 1203,1201 1203,1206")]:
    assert s.count(a)==1; s=s.replace(a,b)
open('scratch/draw.py','w').write(s)
T={'nw':[972,1020,1000,1050],'n':[1036,1084,1064,1115],'ne':[1164,1084,1191,1115],'sw':[972,1212,1000,1242],'se':[1180,1272,1212,1301]}
U={'sw-hall':[950,1284,976,1306],'north-hall':[1006,1120,1028,1138],'east-hall':[1188,1183,1208,1204],'south-hall':[1067,1307,1084,1327]}
h=[]
for k,b in T.items(): h.append(dict(id=f'big-tree-{k}',**{'for':['decorator','reviewer']},text='A very large tree of the big-trees note. Its trunk is joined to the rock on one side by a saddle at about 3 to 4 yalm with sheer sides, so the wall line runs round the open side of the trunk and the tree has no closed ring of its own. A landmark tree here makes the bulge clear.',applies_to={'box':b}))
for k,b in U.items(): h.append(dict(id=f'hall-tree-{k}',**{'for':['decorator','reviewer','surveyor']},text='A very large tree that the brief does not list. The trim cuts it off, so only a thin brown loop with floor inside is left in the picture; mg view shows a solid trunk grown against the wall. The floor inside the loop is left out on purpose, although the data has floor there. A landmark tree belongs here.',applies_to={'box':b}))
h+=[dict(id='root-barrier',**{'for':['decorator','reviewer']},text='Door _7b2: a barrier of big roots lies from north to south right across the south hall, wall to wall, where the way opens and closes. The floor runs on under it and no wall is drawn across. svgq doors calls it "wall through" only because the door box is longer than the hall is wide. The roots would make a good landmark, but must not read as a wall.',applies_to={'box':[1114,1326,1126,1364]}),
dict(id='inner-door',**{'for':['decorator','reviewer']},text='Door _pef stands in this narrow way. It is open in the drawing, with no sign for the door.',applies_to={'box':[1080,1207,1096,1225]}),
dict(id='tops-left-out',**{'for':['decorator','reviewer']},text='The grassy tops at about 8 yalm are not drawn as floor, following the notes tops, real-openings and data-edge. So svgq reach reports the passages at 8.1 yalm as having no floor or as cut off: that is meant. Only the four ways at the doors _7bo, _7bn, _7b8 and _7b7 are open.',applies_to={'box':[888,988,1224,1384]},meant=True),
dict(id='game-map-blank',**{'for':['decorator','reviewer']},text='The game map shows only a blurred wood here and none of these ways. The shapes come from the texture and height maps alone.',applies_to={'box':[888,988,1224,1384]}),
dict(id='ways-out',**{'for':['decorator','reviewer']},text='The ways past the four doors follow the ground seen on the neighbouring maps for about 34 to 40 px. They are marked as not covered: only tree crowns hang over them.',applies_to={'box':[920,1010,1260,1412]})]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Yorcia Weald [U], map 264/8: cartographer, r0

There was no feedback and no finding to answer.

## What I drew

- One natural floor (level 0) with its walls, three rock tops inside it, and short ways out at the four doors _7bo, _7bn, _7b8 and _7b7.
- The walls follow the foot of the rock faces, where the brown ground ends. I drew them by hand from the texture and height maps; the traced lines are broken, and jump between the foot and the top.
- The five big trees of the brief are joined to the rock on one side, so the wall runs round their open side.
- Four more big trees stand against the hall walls, near px (962,1296), (1016,1130), (1198,1194) and (1076,1318). The brief does not list them and the trim cuts them hollow. I found them in the 3D view and left out the floor inside them.

## Left out on purpose

- The grassy tops at about 8 yalm and every passage at that height, as the surveyor advised.
- The small level 1 pieces: they are bits of ledge and tops, not bridges.
- Bushes, large flowers, flat stones, thin roots and the narrow crack at (934,1303).
- The second, higher ledge behind many walls: nobody walks between the two.

## Unsure

- Whether the tops can really not be reached. That is the surveyor's judgement; it was not checked in the game.
- The game map shows only a blurred wood here, so it confirms none of the shapes.
- Whether the root barrier (door _7b2) opens in play. I left the hall open there.
''')
