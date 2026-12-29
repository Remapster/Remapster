import json
b=lambda *v:{"box":list(v)}
CR=["cartographer","reviewer"]
h=[
{"id":"one-level","for":["cartographer","reviewer"],"text":"The map has one level. All level 1 pieces of the brief, also those marked as crossing the floor, are cornices, beams, door lintels, column caps, the stall and the hub's stove. The trim marks them as no floor: draw no bar on floor-L1 and no dashed walls for them.","applies_to":b(180,186,332,326)},
{"id":"built-place","for":["cartographer","decorator","reviewer"],"text":"The brief calls the type a battlefield with the look world, but this is all indoors and built: brick floor, straight walls. Only the strips in the south of the two race halls have a floor of earth.","applies_to":b(180,186,332,326)},
{"id":"corridor-sides","for":["cartographer"],"text":"The preview of the wall lines has none along the sides of the corridors where these are straight and have stairs, nor at some corridor mouths. The corridors have walls on both sides there; the picture shows their edges. Draw them.","applies_to":b(180,186,332,312)},
{"id":"corridor-ends","for":CR,"text":"Five corridors end where the data ends: north (244,188), west (188,253) and (182,269), east (324,253) and (330,269). The preview closes them with a line. The game map lets the lines run out, open. The data has no exit there.","applies_to":b(180,186,332,283)},
{"id":"race-hall-strip","for":CR,"text":"The dark strip in the south of each race hall is floor of earth at the same height (-4) as the brick floor, open to it between the columns. The columns stand on low plinths, with a feed stall in the middle; the game map draws the columns as short strokes. The short black piece to the south (212 to 216 and 297 to 301, y 323 to 326) is a recess or way out in the south wall.","applies_to":b(195,306,317,326)},
{"id":"hub-counter","for":["cartographer","decorator","reviewer"],"text":"In the hub, the ring at (256,276) is a counter with a brick stove in its middle; the game map draws it as a square. The octagon at (256,268) and those in the five alcoves of the stables are rims on the floor, not holes.","applies_to":b(249,262,263,280)},
{"id":"removed-shapes","for":["reviewer"],"text":"Removed: ceilings, roofs, vaults and hanging signs over the halls and corridors, and the upper parts of walls and columns. The game map draws none of them. Columns, counters and stove still show, cut at 3 yalm over the floor.","applies_to":b(180,186,332,326)}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 70/1, Chocobo Circuit, r0

One trim, `halls`. The whole map is indoors and no walkable floor lies over other floor, so one is enough.

- `cut` 3 yalm over the floor: takes away the ceilings and roofs of the hub, the five stables, the desk hall, the two race halls and the corridors.
- Nine `notfloor`, one for each hall: cornices, beams, door lintels, column caps, the feed stalls and the stove in the hub. The data counts them as floor (536 square map units, nearly a tenth), but they are 3 to 7 yalm over the floor and nobody can reach them. They also lifted the cut along the walls, so that a cornice stayed and hid the floor's edge.

Cover: passes, 99.7 % of the trim's target and 99.5 % of all floor. Without the `notfloor` it was 98.0 % (0.9796) and 93.2 %, and failed. "Floor no picture shows" lists four places, all of them cornices round the four side rooms of the east and west stables.

No feedback and no findings in this round. The tracing settings are the defaults.

## Unsure

- The cover says of the four cornices that players reach them. Seen in 3D there is no way up; I did not check it in the game.
- Whether the five corridor ends are ways out. The data has no exit there; the game map leaves them open.
- What the recess in the south wall of each race hall is.
- The octagons in the hub and the alcoves: seen from above and in one view of the hub only.
""")
