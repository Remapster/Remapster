import json
D,R='decorator','reviewer'
h=[
("west-tunnel-end",[R,D],"The game map ends this tunnel at the rockfall near (865, 951), so it is closed there. The tunnel behind it is drawn with data-unreached (F-03), open where the data is cut at (832, 928) and (864, 896). That players cannot pass the rocks is not proven.",[828,892,892,957],True),
("east-rockfall",[R,D],"The same kind of rockfall lies here, but the game map draws this tunnel through, so it stays open. Whether players can pass is not proven.",[1238,942,1262,962],False),
("big-halls",[R],"The two halls are drawn with straight walls in line with the corridors, as on the game map. Left out on purpose: the ledge about 3 px wide and 2 yalm high along their walls, the cut corners and the small pillars where corridors enter.",[984,920,1064,1000],False),
("lift",[D,R],"The three-sided box is the fence and masonry round the lift, open to the east at door _3z5. The platform inside is plain floor and needs the label Elevator. The narrow counterweight well beside it is left out.",[1108,982,1127,1000],False),
("canal-platform",[D,R],"Platform over the water with two arms. The gaps in the south side of the arms are the gates _3z0 and _3z1, where the two tubs hang; no floor lies beyond them. The arms are drawn 1 px wider than they are. The engine on the east side, about (1062, 1045) to (1073, 1072), is no floor and has no outline: a landmark there would explain the platform. Doors _3z2, _3zb and _3zc are small parts of the tubs and need no opening.",[1034,1034,1076,1074],False),
("canal-ends",[D,R],"The canal and its banks are drawn to the edge of the data, x 640 and x 1536, and are open there. The game map shows them only from about x 780 to x 1408 and lets the water fade out. The water could fade at both ends.",[640,1020,1536,1090],False),
("canal-stub",[R],"A tunnel mouth cut off by the data at y 1024, with nothing behind it in the zone. It is open on purpose (E-01); the two loose ends lint names are its sides.",[1490,1018,1516,1034],False),
("exit-caves",[R,D],"The caves behind the two zone lines to Waughroon Shrine lie in context and fade, as they are past the exits. data-covered is set to no: the game map draws their walls solid.",[1020,1200,1142,1334],False),
("mushroom-shelf",[R],"The shelf in the west of this cave has a line only where the step is over 1 yalm; in the middle, about y 1240 to 1249, it is about 1 yalm and taken as walkable.",[840,1227,882,1267],False),
("bridges",[D],"Three timber bridges at x 992, 1120 and 1248: water runs under them.",[985,1032,1255,1079],False)]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b},**({"meant":True} if m else {})} for i,f,t,b,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Palborough Mines, map 143/3, round r0

First drawing of the map. There were no remarks and no findings to answer.

## What I drew
- Laid halls and corridors with straight walls, tunnels and caves with natural ones; the floor changes where the paving ends.
- The canal with both banks, three bridges and the platform with its two gates.
- The passage to 143/2, and the caves past both exits to Waughroon Shrine, as floor in `context`.

## Moved or left out on purpose
- The two big halls have straight walls: ledges, cut corners and small pillars are left out, up to about 3 px.
- Arch pillars along the corridors, rubble, timber and crates are left out.
- Bank lines are moved by 1 or 2 px where the bank would close up between two lines.
- The tubs and the engine at the platform, and the counterweight well beside the lift, are not drawn.

## Unsure
- West rockfall (865, 951): closed as on the game map, the tunnel behind it paler. Not proven that players cannot pass.
- East rockfall (1248, 953): open as on the game map, though it looks blocked in 3D.
- The canal runs to the edge of the data, longer than on the game map. I do not know how far players can walk there.
- Whether players can climb from the banks to the bridges everywhere: the slopes beside them are about 1.2 yalm in places and have no line of their own.

## Checks
`svgq.py finish` still names: two loose ends (the cut tunnel mouth at (1503, 1024)), the island behind the west rockfall, three small door boxes at the tubs, and drops. I read the tallest 40 of the drops: they are the walls of the exit caves, which compose draws, the left-out hall ledges, rubble, bank slopes and the edges of the tubs and engine.
""")
