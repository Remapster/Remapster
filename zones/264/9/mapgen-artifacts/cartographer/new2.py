s=open('scratch/draw.py').read()
o="1059,1242 1056,1259 1057,1286 1047,1296 1042,1315 1042,1328')]"
assert o in s
s=s.replace(o,"1059,1242 1057,1255'),\n('wall-t067d6',F,'1049,1258 1044,1264 1046,1273 1054,1277'),\n('auto',F,'1057,1286 1047,1296 1042,1315 1042,1328')]")
open('scratch/draw.py','w').write(s)
import json
B=lambda i,box,f,t,m=False:dict({'id':i,'for':f,'text':t,'applies_to':{'box':box}},**({'meant':True} if m else {}))
D,R,S='decorator','reviewer','surveyor'
top='The brief lists a passage here at 7 to 16 yalms: only the edge where the data of the wooded hilltops was cut. No way leads out, so there is no floor here on purpose.'
h=[
B('hilltops',[800,872,1328,1332],[D,R],'The green tops of the banks (3.5 yalms and up) are drawn as wooded hills, without floor, on the surveyor\'s judgement: rock faces line the paths and the game map draws masses of trees there. Not proven: near (960, 972) the slope alone would let people up. The land between the paths is for woods.'),
B('mouths',[890,965,1112,1335],[D,R],'Four ways go on to other maps: (1004, 976) and (1100, 1008) to 264/6, (908, 1264) and (1036, 1328) to 264/10. Bushes (the doors _7bd, _7bc, _7b9, _7ba) fill them in the game. They lie open under the trees, so their sides are set to solid lines (data-covered="no").'),
B('gate-7b1',[882,1160,934,1176],[D,R],'A gate of twisted roots (door _7b1) lies across the path from bank to bank. The path is left open, with no line across. It may need a landmark. I do not know whether it works one way only.'),
B('bank-spurs',[940,905,1125,1200],[D,R],'The small rocky banks at (966, 921), (978, 1095), (983, 1175), (1031, 1177), (1045, 1046) and (1105, 1158) are drawn as spurs of the hills behind them. The ground between is 3.5 yalms high or more, about 4 over the path, so no way runs behind them. A big tree stands on the one at (966, 921).'),
B('great-tree',[1040,1252,1062,1282],[D,R],'The wall bulges into the path here: the trunk of a giant tree stands against the bank (seen in 3D). It needs a tree to make sense. The walkable floor of the data runs through it.'),
B('great-tree-trim',[1040,1252,1062,1282],[S,R],'The trim forest cuts this giant tree away and leaves only a ring of its foot, which reads as a cut stump at (1048, 1268). In 3D it is a whole tree.'),
B('level-1',[905,1010,1155,1290],[R],'No floor-L1 is drawn: its six pieces are slivers of roots and bank edges, 13 square yalms at most, and none crosses a path.'),
B('top-south-east',[1050,1277,1070,1332],[R],top,True),B('top-south',[1010,1324,1022,1332],[R],top,True),
B('top-south-west',[880,1258,894,1268],[R],top,True),B('top-south-west-2',[922,1258,934,1268],[R],top,True),
B('top-north',[1146,1002,1158,1014],[R],top,True),B('top-north-east',[1215,1031,1227,1041],[R],top,True)]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 264/9 Yorcia Weald [U], round r0

There were no remarks and no findings, so there is no `replies.json`.

## What I drew

- The forest paths as one natural floor, with two wooded hills standing inside it and the clearing in the east.
- The walls follow the traced lines along the foot of the banks. I closed the gaps between them from the heights and simplified the shape.
- Four ways out: two to 264/6 in the north, two to 264/10 in the south.

## Moved or left out on purpose

- Six small banks at bends of the paths are spurs of the hills behind them, not islands: the ground between is 3.5 yalms high or more.
- Wall drawn round a giant tree at (1048, 1267). The picture shows only a ring there; the 3D view shows a whole trunk.
- The west walls and the west side of the clearing are up to 4 px nearer the path than traced, at the foot of the bank.
- Left out: traced lines round tree trunks and roots on the hilltops, small roots, stones and thin trees on the paths, and the tiny pieces of level 1.
- The game map is faint and does not line up with the data. I used it for the general layout only.

## Unsure

- Whether players can get up on the green hilltops. They are drawn as hills nobody walks on, as the surveyor judged. Near (960, 972) the slope alone would let people up.
- Which way the gate of roots at (908, 1168) opens, and whether it works one way only. The path is open there.
- The sides of the four ways out are solid lines, as only bushes and trees are over them. The style guide does not name this case.
''')
