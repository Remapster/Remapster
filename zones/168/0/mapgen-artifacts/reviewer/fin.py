import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clean: tunnel, corridor and hall are true to the heights, the exit is open and named, and the parts out of reach are pale. No findings. One question is left for the editors: how people get up the rim of the hole at (972, 1086)."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 168/0, Chamber of Oracles

No findings. All 23 cells looked at.

## Routes

- Quicksand Caves exit to the hole in the corridor: H-11, H-10, G-10, G-9, H-9, G-8. Open all the way; the narrow spots are rocks that lean on the wall, as the heights show.
- Hole to the hall: G-8, H-8, H-7. The rim has its line and the red two-way arrow, so a player reads "climb here". Door _4o0 is an open gap.
- Hall to the altar: H-7, H-6, H-5, H-4. Six pillars to walk round; the ramp is the gap in the stage's front, and the heights slope there from 2.3 to -0.6 yalm without an edge. The altar can be recognised.
- Hole to the corridor west of it: G-8, G-9, F-9. Pale and closed at its end; nobody gets there.

## Checks

- reach: the three islands it lists as meant are right; two hang on the rim of the hole, one is the pale corridor.
- drops: ten with no line beside walked floor. Those at x 974 to 1008, y 1430 to 1562 lie past the exit, where nothing is drawn. The rest are the sloped feet of the tunnel's walls and the leaning rock at (984, 1180).
- doors, labels, leaders, lint: nothing.

## Unsure of

- For the editors: do people climb the east rim of the hole, at (972, 1086)? It rises about 3 yalm within about one yalm, and the data has only the way down. The climb arrow is deduced from this being the only way to the hall. If people are carried up, a jump line (E-13) takes its place.
- The cartographer asked about the name. From above, the zone has this tunnel, corridor and hall in the east, three arenas in the middle and another tunnel in the west. "East Entrance" and the cut fit that.
- There is no game map to compare with, so landmarks were judged by the texture, the heights and the 3D view only.
""")
