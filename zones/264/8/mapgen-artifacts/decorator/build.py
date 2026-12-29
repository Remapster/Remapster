import math,re
trees=[("nw",986,1034,8),("n",1049,1097,8),("ne",1176,1097,8),("sw",985,1225,8),("se",1194,1285,8),
("sw-hall",963,1300,6),("north-hall",1018,1125,6),("east-hall",1204,1193,6),("south-hall",1078,1317,6)]
L=[]
wood="M842,968 L880,914 L948,884 L1020,872 L1084,884 L1098,960 L1100,1010 L1138,1010 L1142,940 L1180,908 L1240,936 L1290,990 L1322,1060 L1334,1140 L1326,1230 L1338,1310 L1310,1390 L1250,1446 L1170,1478 L1088,1484 L1010,1470 L930,1448 L862,1400 L818,1330 L796,1250 L800,1160 L816,1070 Z"
L.append(f'<path id="wood" data-layer="decorations" class="rm-s-wood" data-tree="canopy" d="{wood}"/>')
for n,(k,x,y,r) in enumerate(trees):
    N=7; pt=lambda t,q:f"{x+q*math.cos(t):.1f},{y+q*math.sin(t):.1f}"
    r=r-1; st=2*math.pi/N; o=n*.4
    d="M"+pt(o,r*.88)
    for i in range(N): d+=" Q"+pt(o+st*(i+.5),r*1.35)+" "+pt(o+st*(i+1),r*.88)
    L.append(f'<path id="big-tree-{k}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{d} Z"/>')
    L.append(f'<circle id="big-tree-{k}-heart" data-layer="landmarks" class="rm-f-ink_deco" cx="{x}" cy="{y}" r="{2.5 if r>5 else 2}"/>')
L.append('<path id="root-barrier-b" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1126,1334 C1126,1341 1117,1343 1118,1348 C1119,1352 1118,1355 1114,1359 L1118,1359 C1123,1355 1123,1351 1122,1348 C1121,1345 1129,1342 1129,1334 Z"/>')
L.append('<path id="root-barrier-a" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1113,1334 C1114,1341 1121,1342 1120,1347 C1119,1352 1122,1356 1125,1359 L1129,1359 C1125,1355 1124,1352 1124,1347 C1124,1341 1118,1340 1117,1334 Z"/>')
s=open('decor.svg').read()
s=s.replace('<g id="weald" data-name="Yorcia Weald">\n','<g id="weald" data-name="Yorcia Weald">\n'+"\n".join(L)+"\n")
open('out/decor.svg','w').write(s)
