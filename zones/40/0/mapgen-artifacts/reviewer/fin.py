import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and follows its original; all eight places where the game differs were checked against the heights and in 3D and are drawn rightly: the west sea cave gone, the east one blind, the new rocks beside the open tunnel, no exit labels. One small gap in the rock's line beside the tunnel mouth is left, a blemish."
d['new']=[{"role":"cartographer","cell":"F-6/b1","box":[752,728,766,738],"ids":["wall-2","wall-17"],"severity":"low","category":"correctness","title":"The rock's line stops short of the tunnel's west side",
"text":"wall-2 ends at (755,734), and the tunnel's west side wall-17 ends at (762,735). Between them the floor's edge, by way of about (760,730), has no line for some 7 px, so floor and land meet bare beside the mouth. In the height map and in 3D this spot is solid rock, not an opening. Right: wall-2 goes on to the mouth's west corner, the end of wall-17, with the floor's edge along it, and the mouth itself between wall-17 and wall-16 stays open. The original has the same gap; it is raised as this is a listed place, where wall and floor were redrawn."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 40/0, Dynamis - Buburimu

One finding, low: a short gap in the rock's line beside the tunnel mouth (F-6). Nothing sends the map back.

## What I am unsure of

- **The fence at the south gate (I-9, about (1151, 1105)).** In 3D a low plank fence spans the whole gate. The walkable floor runs on under it and the table of differences does not list it, so I left the way open, as on the original. The data here does not show whether the fence stops a player. If it does in the event, T-04 asks for the way to be drawn closed there. An editor who knows the zone can settle it.
- **The blind sea cave (K-6).** The covered way has a dashed line across its closed north end. E-08 speaks only of open mouths and has no rule for a blind end. I read the line as right, since the end is rock under land.
- **The five place names** are the original's; this zone's game map prints none. I judged them by T-03.

## What the tools flag and I let stand

- reach: the 26 islands are the main land itself (there is no exit to start from), spits and islets nobody reaches, and the insides of small rocks.
- lint: the 29 loose ends are short ledges, open mouths of the ways to the beaches, and the wall ends at the covered way.
- leaders: Outpost's leader crosses its own building and one wall, which N-11 allows.
- drops: those with no line that I looked at lie on rough slopes and small rocks, as on the original. I did not check each of the 1112 beside walked floor.
- decor-check: rocks and the lighthouse lie on their own outlines; one rock touches the road's edge.
""")
