import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map matches the game map and the data: all halls, corridor rings, doors and the lift shaft are there, walls join and every way is open. Left are small stray tone patches on the twelve ramps to the diamond halls, a faint Elevator label on the dark shaft, and a shallow recess in the west hall that is drawn straight."
d['new']=[
{"role":"compose","cell":"G-6/d3","box":[920,788,932,800],"ids":[],"severity":"low","category":"wrong","title":"stray darker patches on the ramps to the diamond halls",
"text":"Where a ramp changes from the main shade to the dark one, a small angular patch of the dark shade lies loose in the lighter floor, a few px before the real edge of the shade. The height map climbs smoothly there, so there is nothing to show. Right is one clean step from shade to shade across the ramp, as on the ramp in D-9. It shows on all twelve ramps, three to each diamond hall. Also in: F-7/d3, I-6/c3, H-7/c3, J-7/d3, G-8/c3, F-9/c3, I-8/d3, J-9/c3, H-9/c3, G-10/d3, I-10/c3."},
{"role":"compose","cell":"H-8/c3","box":[1008,1012,1096,1040],"ids":["lift.elevator"],"severity":"medium","category":"readability","title":"Elevator is faint on the brown shaft",
"text":"The label is half-strength brown on the brown fill of the pit, with only a pale rim to set it off, so at normal size it is hard to read. Its place and type are right. Right would be a label that stands out from the pit's fill, by a stronger ink or a lighter ground behind the letters. compose sets both, so the decorator cannot mend it."},
{"role":"cartographer","cell":"D-8/c3","box":[513,1019,523,1085],"ids":["wall-t5c991","wall-t36855"],"severity":"low","category":"correctness","title":"the recess round the west hall's west door is drawn straight",
"text":"The game map steps the hall's west wall out on both sides of the west door, and the data has floor and wall lines there too (wall-t67f1f and wall-ta0610), about 7 px or 4 yalm further west, from y 1021 to 1083. That is deeper than the nooks that may go (W-07). The drawn wall runs straight through at x 521. The walkable floor stops at x 521, so nobody loses a way. Right: the wall steps out to about x 514 along wall-t67f1f and wall-ta0610, with floor in it, and the door gap of 12 px stays."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 274/2

All 92 cells looked at. No way is blocked and no hall or corridor is missing. Three findings: two for compose, one low one for the cartographer.

Unsure of:

- **East niche (L-8).** It is drawn closed and follows the walkable floor. The game map draws a wider bay there, and a zone marker lies behind it at (1627,1054), but the brief lists no exit. In 3D it looks like a closed gate or wall. If it is an exit, the wall must open and an exit label is missing. Somebody who knows the zone should say.
- **West recess (D-8).** The data and the game map show it, but its floor is not walkable. So it is low.
- **Dividing walls in the four inner halls (F-6, J-6, F-10, J-10).** The game map leaves them out. I took the roles' word that they are real walls with one door each; the wall lines and doors in the data agree.
- **Diamond crosses.** The drops the check names there have no line. That is right if people walk over them, as the walkable floor says; the picture shows a pit.
- **Elevator.** One label for four lifts reads well enough to me. The game map prints no name there.
""")
