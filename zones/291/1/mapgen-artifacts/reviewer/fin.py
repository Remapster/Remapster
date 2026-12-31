import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four changed remarks are all followed: the closed banks are heavy and only the places where people step into the water stay light, the rock at the shrine ends in one corner, the large gate stands on the way below the cleft, and three small gates stand over the steps. Nothing else was lost: walls, ways, wood and exit are as they were. One low finding goes to compose, about the straight ends of the rivers' water."
d['remarks']={
"cartographer:closed-banks":"followed: wall-1, 3, 4, 6, 7, 8, 11, 13, 16, 20, 24, 29, 33, 36, 40, 44, 47, 51 and 83 are natural walls, and only wall-2, 5, 9, 30, 39 and 42 are the lighter shore, on the points of the remark; the south bank in F-12 and the broken bridge ends kept their thin edge",
"cartographer:shrine-rock-spike":"followed: the rock's line ends at (1414,1081) on the end of the bamboo wall, in one corner with nothing past it",
"decorator:gate-on-the-way":"followed: the gate stands upright below the open cleft, 45 px wide, its feet at (1392,1152), clear of both lines; the arrow starts below it at y 1156, and the name, pillars, steps and boulders stayed",
"decorator:gates-over-the-steps":"followed: the ten thin lines are gone, and three small gates stand at y 1003, 1020 and 1039, clear of both walls, with the track showing between their legs"}
d['new']=[{"role":"compose","cell":"E-10/a2","box":[584,1252,602,1276],
"ids":["water.middle-river","water.northwest-river","water.east-river","water.south-river"],
"severity":"low","category":"design","title":"The rivers' water stops at a straight edge instead of fading out",
"text":"Where the rivers run on beyond the end of the data, the banks stop apart as S-05 asks, but the water between them ends in full colour at a straight cut, here from (587,1268) to (596,1273). On the game map these rivers fade out into the paper. Right: the water fades out softly between the two banks over their last stretch, with no line across; the banks stay as they are. Also in: E-6 (682,777), F-5 (802,620), J-5 (1308,592), J-9 (1254,1164), G-12 (892,1580), and E-13 (684,1615) beside the south dome."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 291/1 (Reisenjima), run for ticket #927

All 36 cells looked at. The four changed remarks (closed-banks, shrine-rock-spike, gate-on-the-way, gates-over-the-steps) are followed. One new finding, low, for compose: the rivers' water ends at a straight edge.

## Routes

- Exit to Reisenjima Sanctorium to the bridge in J-6, by K-9, K-8, K-7, J-7, J-6: open all the way. The large gate stands below the open cleft and the arrow leads on from it; the three small gates stand on the track and do not look like a barrier.
- Bridge in J-6 to the glade in J-7: open by the path. The way down the river bed is open too, but the map hardly shows it now: people step in north of the bridge and out at the glade, and both banks between are heavy, as remark closed-banks asks.
- Bridge in J-6 to the ruin's meadow, by J-5, I-5, H-5, H-6, G-7: open; the nook at (1055,645) and the bay at (1015,750) are dead ends with a plain wall.
- Ruin's meadow to the big clearing, by G-7: down over the retaining wall by the red arrow, or round its south end; both are clear.
- Big clearing to the western clearing (F-6) and north to the river (G-6, G-5, F-5): open. At the river's bend the light shore on both sides shows the way across to the strip with the small shrine.
- Ruin's meadow to the bridge in F-8 and on to the bridge in E-10, by G-8, F-8, F-9, E-9: open. The pool's shore is light along the floor, all other banks there are heavy.
- Bridge in E-10 to the broken bridge in F-12, by E-11, F-11: open on both sides of the thicket; ends at the broken bridge, with the south dome behind it.

## Unsure

- The river ends: earlier reviews let them pass. The style guide now asks for water that fades out there (S-05), and the game map shows it so, so I raised it for compose. It sends nothing back.
- The small strip in F-10, about (720,1240): stops.geojson has a drop from it into the river bed with no way back. Its bank is a closed wall now, as remark closed-banks asks, so I asked for no red arrow. If people can drop there in the game, it needs one (E-09).
- The floor south of the broken bridge in F-12 keeps a thin shore, though the bank opposite is closed. The remark asks for exactly this.
- From earlier runs, still so: the two lines at the exit's mouth taper, as compose does at open ends; the domes are a paper ring with a brown shape where the game map has a soft dark blot; the small blot at (1054,807) follows the game map alone.

## Tools

- reach: only places that handoffs explain.
- doors: _831 and _832 lie in the water.
- lint: 30 loose ends. They are river ends, the ruin's walls, the retaining walls, the exit's mouth and the rock at the shrine, all of which end in the open.
- labels and leaders: clean. The name of the exit stands about 10 px from the large gate.
- drops: the tallest are the torii, the gate and boulders. I did not look at the 42 small ones that the tool leaves out of its list.
- decor-check: the footpath's soft edge touches the walls in the narrow ways; it reads well.
""")
