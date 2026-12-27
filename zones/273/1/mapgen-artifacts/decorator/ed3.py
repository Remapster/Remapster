import json
s=open('scratch/build.py').read()
for a,b in [("M1009,592 L1014,588 L1018,592 L1017,594 L1013,595 L1010,594 Z","M1011,592 L1014,590 L1017,592 L1017,594 L1014,595 L1011,594 Z"),("M1009,593 L1010,594 L1013,595 L1017,594 L1018,592","M1011,594 L1014,595 L1017,594")]:
    assert a in s; s=s.replace(a,b)
open('scratch/build.py','w').write(s)
H=[{"id":"pool-cave-wall","for":["cartographer"],"text":"The cave wall at the end of the north shaft cuts across the pool. The texture shows rock round the whole pool, which reaches from about x 1008 to 1018 and y 586 to 595; the wall runs through it at (1009,592), (1014,588), (1018,592). Please take the wall round the pool, and cut the pool out of the floor. The pool then shows whole.","applies_to":{"box":[1000,580,1032,602]}},
{"id":"pool-on-landmarks","for":["reviewer"],"text":"The pool is on the drawing layer landmarks, not water: the floor runs on under it and would hide it. Only the part inside the wall is drawn, so it is smaller than in the data. It goes to water when the floor is cut out, see pool-cave-wall.","applies_to":{"box":[1000,580,1032,602]}},
{"id":"shaft-not-green","for":["reviewer"],"text":"The game map has a green disc where the drawing has a pit. The data and the 3D view show dark rock at about -50 there, and no water, so it stays a pit, with nothing added.","applies_to":{"box":[1200,1370,1280,1448]}},
{"id":"one-way-along-tunnels","for":["reviewer"],"text":"The eight red arrows run along the tunnels, not square to the slanted ledges: square to them, the heads would lie on rock. They are 10 % smaller than the stencil, as a group; the tunnels are about as wide as an arrowhead, so the heads touch the walls in places. Each goes from the high to the low side in the height map.","applies_to":{"box":[530,640,1200,1080]}},
{"id":"no-arrow-hall","for":["reviewer"],"text":"No red arrow at the four short ledges beside the rock bridge: the data does not show whether people can jump down to the hall. None at the wall at (957,1375) either: the game has a climbing point there, so it may work both ways.","applies_to":{"box":[1184,864,1244,924]}},
{"id":"cirdas-label","for":["reviewer"],"text":"The game map prints no name at the way to Cirdas Caverns. The name is from the exits data.","applies_to":{"box":[1250,1176,1610,1320]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 273/1 (Woh Gates), round r0

There were no remarks and no findings.

## Drawn
- The small pool at the end of the north shaft (H-5), as a pond with a thin edge.
- Eight red one-way arrows at the drops of about 9 yalms: six in the west maze, two in the north ways. The height map confirms each direction.
- The five exit labels, each arrow from the end of its drawn way. Four names stand where the game map prints them; three of those moved 6 to 30 px up, off a grid line. Cirdas Caverns is not on the game map and stands at the end of its way.

The game map names nothing else. The slopes show no lines across the climb, so there are no stairs. There are no trees: the plants in the shaft are too small a thing to draw.

## Unsure
- Pool: the cave wall cuts across it, so only a part shows. The cartographer is asked to move the wall.
- Shaft (J-11): green on the game map, a pit here. The 3D view shows dark rock and no water.
- Middle hall and end chamber: no arrows, as the data does not show whether people can drop there.
- The one-way arrows are about as wide as the tunnels and touch the walls.
""")
