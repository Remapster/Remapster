import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('spire-landmark','spire-label','grid-signs')]
h+=[{"id":"spire-landmark","for":["reviewer"],"applies_to":{"box":[1052,1107,1124,1192]},"text":"The Spire is the stencil spire, seen from the front, in its own size of 71 by 85 px, by the remark spire-tower-from-front. Its foot is at about y 1189 and its middle at about (1088,1149). Its fill is the light floor colour that the stencil brings along, not the paper colour the remark speaks of; I did not change the stencil."},
{"id":"spire-label","for":["reviewer"],"applies_to":{"box":[974,1310,1202,1360]},"text":"By the remark spire-no-exit-arrow this one exit has no arrow and no leader, and its name stands under the island with its middle at (1088,1333). There the grid line y 1344 runs through the lower part of the name, against N-04, and svgq.py labels reports that and the distance to the exit. I kept the place because a remark goes before the style guide. To clear the line the name would have to go up to about y 1321, about 2 px from the island's south end."},
{"id":"grid-signs","for":["reviewer"],"applies_to":{"box":[411,375,1643,1608]},"text":"The 38 grid signs, ids grid-edge-1 to -38, stand in the order of the remark grid-signs-at-edges and as it gives them, but for one: grid-edge-7 in H-9 has its foot at (1032,1102) and not (1028,1102), because at the given spot its bars reached about 5 px onto the floor at (1003,1081). In the bay it stands in, which is hardly wider than the sign, its bars still touch the outline on both sides. Where the edge slants, one end of a foot lies up to about 3 px inside the edge line. grid-edge-15 in I-9 and grid-edge-38 in J-11 stand about 5 px off a slanted edge, as given; nearer, they would lie on floor."}]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator report, 18/0 Promyvion - Dem, r0 of the run of 2026-12-31 for the regeneration ticket

I went on from the last decor. The three new remarks are done; there were no open findings.

## The remarks
- **spire-tower-from-front**: done. The Spire seen from above (spire-base, spire-rings, spire-core) is out. The stencil `spire` stands in its place, upright, 71 by 85 px, its foot at about y 1189. Floor is free on all sides.
- **spire-no-exit-arrow**: done. The exit keeps its entry and link, without an arrow. The name "Spire of Dem" has its middle at (1088, 1333), without a leader.
- **grid-signs-at-edges**: done, all 38, at the given places, sizes and turns. One is moved: the sign in H-9 has its foot at (1032, 1102), 4 px east of the given spot, because its bars lay on the floor west of it.

## Kept as it was
- The 16 platform symbols, the four mill towers and the three rings with posts.
- No water, stairs or red arrows. The exit is the only name.

## Checked
- I measured the bars of every sign against the drawn floor, and looked at the preview of all five parts and the Spire.
- `decor-check` and `leaders` report nothing. `labels --full` reports the name of the Spire, see below.

## Unsure
- The grid line at y 1344 runs through the lower part of the name "Spire of Dem", against N-04. The remark gives this place, so I kept it. About 12 px higher the name would clear the line, but nearly touch the island.
- The sign in H-9 fills its small bay, and its bars touch the outline on both sides. A narrower sign, such as the 32 px one in I-9, would have more room.
- The stencil of the Spire is filled with the light floor colour, not the paper colour the remark names.
- Still open from before: whether the editors want the platform symbols and the bare trees (handoff `platforms`, `left-out-small`).
''')
