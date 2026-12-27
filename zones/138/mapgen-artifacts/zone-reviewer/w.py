import json
L=["ledge-%d"%i for i in range(1,13)]
new=[
{"map":"138/3","role":"decorator","cell":"G-6/c4","box":[870,806,922,858],"ids":L,"severity":"medium","category":"missing",
"title":"The one-way drops into the four rotundas have no red arrow",
"text":"People drop from map 138/2 through its four round holes (floor at 24 yalms) into these rotundas. Twelve corridor mouths, three in each rotunda, stand over the rotunda floor: in the north-west one at about 8, 4 and 0 yalms, over a floor at about -4 (height map, castle trim). Someone can go from a mouth down to the rotunda floor, but not back up, so whether they land on a mouth or on the floor decides which halls they reach. The map shows only a closed outline round each mouth and does not say which way it works. E-09 asks for a red arrow across the edge of a drop that works one way only. Right: the stencil rm-one-way on the inner edge of each mouth (ledge-1 to ledge-12), tail in the corridor, head on the rotunda floor. The rotunda is about 52 px wide: if three arrows do not fit in one, say so and show what does. The holes on map 138/2 stay without an arrow (W-11). Also in: G-7, H-6, H-7, I-6, I-7, G-9, H-9, I-9."},
{"map":"138/3","role":"compose","cell":"G-6/c4","box":[870,806,922,858],"ids":L,"severity":"low","category":"missing",
"title":"No shadow at the foot of the drops in the four rotundas",
"text":"The mouths of the corridors stand about 4 to 12 yalms over the rotunda floor, and the floor under them has the same even tone as the mouths (#e4d7b9 on both sides of ledge-1). The drops of 4 yalms in the great hall of this map, and the ledges of maps 138/1, 138/2 and 138/4, have their soft shadow. H-06 asks for one at every drop. The image in the mask rm-drops of map.svg covers only the great hall (x and y about 876 to 1108 px), so the rotundas get none. Right: the shadow on the rotunda floor along ledge-1 to ledge-12. Also in: G-7, H-6, H-7, I-6, I-7, G-9, H-9, I-9."}]
json.dump({"format":"remapster-review-delta/1","summary":"The four maps fit together: the passage between 1 and 2, the two stairways between 2 and 3, and the holes from 2 to 3 and from 3 to 4 lie at the same places and are open on both sides. Names, exit labels, walls and stairs look like one hand. On map 3 the one-way drops in the rotundas lack their red arrows, and their shadows are missing.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 138

Two findings, both on map 138/3: no red arrows at the twelve one-way drops in the rotundas (decorator, medium), and no shadow at their foot (compose, low).

The passages agree: 1 and 2 at the west door, 2 and 3 at the north and south stairways, the four round holes of map 2 over the rotundas of map 3, and the hole in the great hall of map 3 over the middle of map 4. No floor is drawn on two maps beyond the strips at the passages, and I found none of the walkable floor missing.

## Unsure

- Whether three red arrows fit in one rotunda, about 52 px wide. No finished map here has the stencil, so I could not measure it.
- That nobody can climb back up is from the heights (4 yalms or more, no stairs in the height map), not from the game itself.
- The great hall of map 3 has drops of 4 yalms too (ledge-13 to ledge-16) and no stairs. I left them out of the finding: they may need arrows by the same rule. The ledges of maps 1, 2 and 4 have stairs beside them, so they are not one-way.
- Map 4 has no passage in the data but the hole above it. The four round pads there look like the way out, by a warp. I did not verify that, and the map does not say it; signs for warps are not built yet.
- The hole in the great hall has an uneven outline and those of map 2 are round. I left it: the data shows a broken edge there.
""")
