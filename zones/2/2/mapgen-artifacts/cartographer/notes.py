import json
B=lambda i,f,t,b,m=False:{"id":i,"for":f,"text":t,"applies_to":{"box":b},**({"meant":True} if m else {})}
d,r="decorator","reviewer"
json.dump([
B("east-bank",[d,r],"The east bank is real ground, 2 to 19 yalms high, that the game map leaves blank. The walkable data does not join it to anything, so its cliff line and its shore are both light (F-03, data-unreached), as on 2/1. The outer shores of the river stay dark. The island is meant.",[1134,894,1302,1158],True),
B("rock-tunnel",[d,r],"The covered way from the San d'Oria valley to the North Landing. The game map leaves it out and shows the two parts apart; people walk through it. Paper colour with dashed sides, open at both mouths (E-08).",[904,934,950,985]),
B("sandoria-gate",[d,r],"The gatehouse to Northern San d'Oria stands across the north end of the valley. Its passage is under the hill, so its sides are dashed. The game map closes the valley there and has only the arrow.",[884,846,908,884]),
B("dock",[d,r],"The wooden dock of the North Landing, laid floor. Its true width is about 5 px; it is drawn about 1 px wider so that floor shows between its two lines.",[1024,1030,1044,1050]),
B("ferry",[d,r],"The door _02u lies in the box of the ferry that ties up at this dock, not in a wall, so the end of the dock stays closed. No picture shows the ferry; no floor is drawn for it.",[1028,1008,1067,1046]),
B("narrow-shelf",[r],"A shelf 5 px wide runs between river and cliff to the small headland and is walkable in the data. It is drawn 1 to 2 px wider so that it reads as a way. The game map does not show it.",[1040,1060,1126,1080]),
B("river-ends",[d,r],"The river runs on past both ends of the map. The shores end open at the north, y 736 in the east and y 752 in the west, and at y 1220 in the south-east. The last 36 px of the south-east shore, past the end of the data at y 1184, follow a 3D view of the zone. The last 16 px of the north-west shore follow the game map; the data stops at y 768. Water should fade there, with no line across.",[1100,732,1340,1224]),
B("south-passage",[d,r],"The low west bank runs on to North Bank on map 2/1. Nobody can reach either, so the shore and the back are light on both maps (F-03, Z-01). The strip past y 1184 has no measured data here: its shore follows the game map, its cliff side was drawn by eye from a 3D view of the whole zone.",[1136,1182,1216,1222]),
B("south-cliffs",[r],"The other ways to 2/1 in the brief here are cliff tops at 13 to 43 yalms, no ways. No floor is drawn.",[1116,1180,1137,1188],True),
B("river-bed-south",[r],"The way to 2/1 listed here is the river bed, 12.8 yalms under water, no floor.",[1204,1180,1326,1188],True),
B("south-east-cliff",[r],"The way to 2/1 listed here is a cliff top at 41.6 yalms, no way. No floor is drawn.",[1332,1180,1350,1188],True),
B("logs",[d],"Four logs float in the water beside the dock, with short rows of posts. Not drawn here.",[1008,1024,1026,1040]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 2/2, Carpenters' Landing, r1

## Findings
- F001, fixed: `wall-tbeb37`, `wall-tdd7a0` and `wall-t0e072` now have `data-unreached`, so the west and east banks have light lines, as on 2/1. The walkable data of this map agrees: the west bank joins neither the landing nor anything else here.
- F002 is the decorator's, but it also asks for the east shore to go on past the passage. That shore is a wall, so `wall-4` now runs on to y 1220.

## Drawn (from r0)
- The San d'Oria valley, with the gatehouse and its passage as the exit.
- The rock tunnel to the landing, as a covered way. The game map leaves it out.
- The North Landing with its dock, and the shelf to the small headland.
- The west and east banks, which nobody can reach. The game map leaves both blank.
- Both shores of the river, one line each. The ledges on the northern arm have no floor.

## Moved or left out on purpose
- Broken traced lines were joined and simplified. Lines on cliff tops, at the straight ends of the terrain, and round trunks, rocks and bushes were left out.
- The drops still listed by the check are, as far as looked at, trunks, plants, rocks, cliff slopes and the cut edge of the gate passage.
- The dock and the shelf are 1 to 2 px wider than in the data, so that their floor shows.
- The door _02u has no opening: it belongs to the ferry.

## Unsure
- This map has no measured data past y 1184. The west bank's shore there follows the game map; its cliff side and the end of the east shore are by eye from a 3D view.
- The last 16 px of the north-west shore follow the game map, as the data stops there.
""")
