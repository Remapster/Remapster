import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear map of a single arena: a closed ring of grass round a mound nobody gets onto, with bamboo that explains both edges. Rim, mound, gates and floor agree with the data. The leaning stone now has the shape it has in 3D, and nothing else is open."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"Compared with the 3D view from the east-south-east: stone.leaning is broad, widest in the middle, its curved left side rises to one sharp tip and a slanting edge runs down to the right. Both bands of stone.leaning-band follow the left curve. The foot stands about 10 px clear of the mound's line."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, Reisenjima Henge (292/106)

All 72 cells looked at. No new finding. F001, the leaning stone, is fixed, so nothing is open.

## The ticket

The stone (J-7, J-8, K-7) was held against the 3D view from the east-south-east. It is broad, widest in the middle, with a curved left side that rises to one sharp tip. Both bands follow that curve. Its foot is about 10 px clear of the mound's line.

## Routes

The map has no exit, passage or named place, so the walk starts on its largest floor.

- West gate round the north to the leaning stone: D-8, D-5, H-5, K-5, K-7, J-7. Clear all the way. The gate looks like a possible exit, but the line behind it is closed, and the data has no exit there. The stone now reads as a standing stone.
- Leaning stone round the south back to the west gate: J-8, K-9, K-11, H-11, E-11, D-8. Clear, no gap in either edge.
- West gate straight east to the mound: D-8, E-8, F-8. The way ends at a closed line below the row of gates. The handoff mound-way-up names a low fence there, and the floor data ends.

## Checks

- lint, doors, drops, labels, leaders and decor-check are clean. There are no doors, labels or leaders.
- reach lists the floor as cut off from any exit. The reason in rims-from-floor-data is good: the data has no exit (T-06).
- The seven unseen walls of stops.geojson lie on or close to the rim and the mound's edge.
- The mound rises to about 16 yalms and nobody gets onto it: closed outline, bare paper (F-05).
- The ground outside the rim is left out, which is right for a single arena.

## Unsure

- wood.rim: T-06 says nothing is invented round an arena, and no game map shows what to draw. The 3D view shows dense bamboo, so I let it stand. An editor may see it otherwise.
- The six gates and the second stone west of the rim are left out. I agree, as they would look like a way in.
- gate.west stands 17 px east of its true place, to keep the upright stencil clear of the rim. I let it stand.
- Bushes hide the stone's foot in the 3D view, so the straight line at its foot could not be checked there.
- With no game map, no landmark could be compared with one.
""")
