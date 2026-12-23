import json
A=["cartographer","reviewer"]
def n(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
n("lift-disc",A,"The round floor of the lift shaft is walked on (height -16.8) but the zone has no mesh for it: the pictures show it empty, with only the thin ring of the shaft wall. The game's map draws it as a full circle about (256,256), radius about 14 map units. Draw it from that ring, not from the picture. The stray wall line at (259..271, 258..266) comes from the edge of the partial floor data here and is no wall.",[241,241,271,271]),
n("east-stairs",A,"The staircase of the east hall climbs from the hall floor (-16) at (282,256) west to a landing (-12), then north and east along the walls to about (283,244), towards map 9/5. It stands over the hall floor: halls shows the staircase, under-stairs shows the same storey without it. The game's map draws the hall without a staircase.",[273,241,287,271]),
n("under-stairs-layer",["cartographer"],"under-stairs differs from halls only in the east hall. Everything else on it is the same floor and walls again.",[273,241,287,271]),
n("open-pits",A,"The white areas beside the floor of the north hall, the west hall, the north-east room and the south-west room are open drops with no floor of this map in them. The thin outlines and half circles beyond them are the far walls and pillars, cut low. The ceiling slabs that hung over them were removed: no floor is under them.",[209,209,271,271]),
n("floor-hole",["cartographer"],"The small square hole in the floor of the south-east room at (264,296) is real; the marker drop_l stands on it.",[262,294,266,298]),
n("stepped-passages",["cartographer"],"The wall lines have gaps along the two stepped passages: the way to Beaucedine Glacier (x 307 to 349, y 285 and 291, then south at x 349 and 355 to y 304) and the west passage (x 213 and 219, y 226 to 238). The walls are there, straight along the edge of the floor on both sides. No tracing setting that was tried closed the gaps.",[213,213,356,305])
],open("out/handoff.json","w"),indent=1)
open("out/notes.md","w").write("""# Pso'Xja 9/6, round 1

## Layers
- `halls`: the whole map. It has one storey, climbing from -16.8 to 0 in the two stepped passages. Cut 2 yalms over the floor (4 left arches and vaults over the edges and failed the cover), ceiling slabs over the pits dropped by name, the staircase of the east hall kept.
- `under-stairs`: the same storey without that staircase, because walkable hall floor goes on under its landing and upper flight (about 90 square map units).

Cover: halls 99.3%, under-stairs 99.4%, all floor 99.2%. Passed.

## Notes and findings
None were given.

## Unsure
- Whether a second layer is worth it for the floor under one staircase. Hiding it would leave the whole floor at about 97%, under the gate.
- The lift disc has no mesh (267 square map units of floor are bare in all, most of it here). No trim can show it. It was left in as floor, not marked as scenery.
- Wall lines are missing along the stepped passages. Tried without effect: cliff_drop_yalm 2, reach_yalm 4, waist_yalm 0.5, gap_yalm 8, and a cut at 3 and 4. No tracing setting was saved.
""")
