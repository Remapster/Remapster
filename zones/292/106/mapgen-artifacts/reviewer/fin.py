import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear map of a single arena: a closed ring of grass round a mound nobody gets onto, with bamboo that explains both edges. Rim, mound, gates and floor agree with the data. Only the leaning stone could be easier to recognise."
d['new']=[{"role":"decorator","cell":"J-7/d3","box":[1306,908,1350,972],"ids":["stone.leaning","stone.leaning-band"],"severity":"low","category":"readability","title":"The leaning stone has a blunt top",
"text":"stone.leaning is drawn as a narrow bent slab with a blunt, cut-off top, so on the whole map it is hard to say what it is. In the 3D view from the east-south-east (mg view --at 1420,1000 --yaw 285) it is a broad carved stone whose curved left side rises to one sharp tip, with a slanting edge down to the right. Right: the same place and about the same height, wider in the middle and ending in one point, with the two bands of stone.leaning-band following its curve. Its foot stays clear of the mound's line. Also in: J-8, K-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Reisenjima Henge (292/106)

All 72 cells looked at. One finding, low: the leaning stone's blunt top (J-7).

## Routes

The map has no exit, passage or named place, so the walk starts on its largest floor.

- West gate round the north to the leaning stone: D-8, D-5, H-5, K-5, K-7, J-7. Clear all the way. The gate looks like a possible exit, but the line behind it is closed, and the data has no exit there. Raised: the stone's top.
- Leaning stone round the south back to the west gate: J-8, K-9, K-11, H-11, E-11, D-8. Clear, no gap in either edge.
- West gate straight east to the mound: D-8, E-8, F-8. The way ends at a closed line below the row of gates. The data agrees: a low fence stands there and the floor ends.

## Checks

- lint, doors, labels, leaders and decor-check are clean. There are no doors, labels or leaders.
- reach lists the floor as cut off from any exit. The reason in rims-from-floor-data is good: the data has no exit (T-06).
- drops lists four spots beside the walked floor: two are the leaning stone, two the beam of the west gate. Neither is a ledge.
- The seven unseen walls of stops.geojson were compared with the rim and the mound's edge; they lie on or close to the drawn lines.
- The mound rises to about 16 yalms and nobody gets onto it: closed outline, bare paper (F-05).
- The ground outside the rim is left out, which is right for a single arena.

## Unsure

- wood.rim: T-06 says nothing is invented round an arena, and no game map shows what to draw. The 3D views show dense bamboo there, so I let it stand. An editor may see it otherwise.
- The six gates and the second stone west of the rim are left out. I agree, as they would look like a way in.
- gate.west stands 17 px east of its true place, to keep the upright stencil clear of the rim. I let it stand.
- With no game map, no landmark could be compared with one.
""")
