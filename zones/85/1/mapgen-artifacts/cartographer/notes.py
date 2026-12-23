import json
h=[]
def a(i,f,t,b): h.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
D=["decorator","reviewer"]
a("river-water",D,"The river is the unfilled channel between the walls, about 14 to 20 px wide, with bare paper in it until water is drawn. Fill it from shore to shore, on under the bridges too. The thin lines inside it (water edge) are the feet of low banks: the ground behind them is floor. The game map draws those bends as water.",[519,660,1270,1460])
a("river-banks",["reviewer"],"About 20 small banks beside the river are floor nobody reaches from the ways without wading; reach lists them as islands. That is right. Banks under about 100 square px, seven or more slivers, are left out and count as river.",[519,660,1270,1460])
a("river-ends",D,"The river's ends at the edge of the data are open on purpose. In the north the drawing follows it to x 960, further than the game map, which starts it near y 740: banks people can stand on lie there. In the west it stops at the rocks at (531, 934), where the game map starts it; the stretch west of that has no floor and is left out. In the south it ends open at y 1456.",[519,660,1270,1460])
a("bridges-wider",D,"The six bridges over the river are drawn 8 to 10 px wide; in the data they are about 5 px. At true width the two edges would run together. The river's edge under them is dashed.",[797,859,1200,1252])
a("abbey-ledges",D,"Two rings of ledges. The outer one is the drop of 4 to 5 yalms from the grass to the cobbled path in the north-west and to the river; the tracer missed it at the path, the height map shows it. The inner one is the edge of the mound, about 6 yalms high. In places a narrow ditch lies along it, drawn as this one line. The bent bridge at (1074, 1028) is the only way up.",[993,991,1122,1117])
a("abbey-building",D,"The abbey itself is not drawn, only the floor under it. It needs its landmark: without it the mound looks empty.",[1026,1036,1068,1092])
a("huts",D,"The twelve small built rectangles in the yards are huts nobody enters: solid, no door on purpose. The game map leaves them out. The open sheds are not drawn.",[700,745,1490,1290])
a("pond-edge",D,"The pond is a hole in the floor with its shore as a thin water edge; the shore line is yours to keep under the pond. The rock pillar at (1254, 1044) is not cut out of the floor.",[1229,968,1328,1047])
a("pond-south-ledge",D,"The line across the way at (1249, 1057) is a drop of 2.7 to 4 yalms, not a mistake: nobody walks up there.",[1238,1050,1260,1062])
a("dark-hollows",D,"Four dead ends stop at a slanted line: a pit lies behind each, at (604, 1008), (996, 1236), (1592, 1124) and (1132, 732). No floor. The game map has gold spots at the first three.",[587,716,1595,1245])
a("exit-road",D,"The road past the exit goes east and then north, as in the data. The game map draws it straight north. The drawn piece ends at (1377, 740).",[1348,736,1393,820])
a("way-to-85-0",D,"At (543, 1088) the way south is drawn as open floor, not as a room behind door _2d2: the game map draws it as a way, and people walk through it to the other map. The west branch of the game map belongs to map 85/0.",[527,1048,572,1126])
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Lavaule [S], map 85/1, round r0

First drawing. There were no remarks and no findings.

## What is drawn
- The ground of the fort as natural floor, with natural walls along the traced lines. The game map and the drawing agree nearly everywhere.
- The river as an open channel, redrawn as one line along each shore. Low banks people can stand on are floor with a water edge.
- Six bridges over the river, with the shore dashed under them, and the bent bridge up to the abbey's mound.
- Twelve huts and the two gates with built walls.
- The road to Jugner Forest [S] and the two ways to map 85/0, a little past the edge.

## Added, the traced lines did not have it
- The ledge between the cobbled path and the abbey grounds, 4 to 5 yalms. The game map has a line there too.
- The parts of the mound's ledge in the west and east that were missing.
- The ledge south of the pond, as the surveyor asked.

## Moved or left out on purpose
- Bridges are 8 to 10 px wide instead of about 5, so that both edges can be told apart.
- The river west of (531, 934) is left out: no floor, and the game map starts there.
- Slivers of river bank under about 100 square px, the sheds, and the low rock scree inside the yards have no lines of their own. The scree has steps of about 2 yalms close beside the walls; the wall stands for it.
- The abbey's own walls are left to the landmark.

## Unsure
- Whether the river banks should be floor. The game map paints the whole width as water.
- Whether the huts should stay. The game map leaves them out.
- How far the north end of the river should reach: the game map stops about 80 px earlier.
- Whether the road past the exit should follow the data (east, then north) or the game map (straight north).
''')
