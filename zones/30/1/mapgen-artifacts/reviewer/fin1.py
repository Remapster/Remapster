import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"K-11":"south island 4 as before; clean","L-11":"corner island's foot and south island 5 as before; clean"})
d["summary"]="The north valley is right now: its two halves are parted by a cliff and its west edge lies where the ground ends. The pit is an even ring, the coast keeps closer to the data, and the hill lines join in points beside the tunnel. Nothing is left for the roles; only the exits wait for the editors."
d["changes"]=[
{"id":"F001","status":"fixed","why":"floor-3 ends at (914, 841) and floor-23 starts at (905, 857), with wall-5 as the cliff between them, as in the height map and on the game map"},
{"id":"F002","status":"fixed","why":"wall-51 follows the real edge by (861, 910) and (880, 910) and south along x 881; no floor lies over the gap any more"},
{"id":"F003","status":"fixed","why":"wall-2 is a ring with four corners on the edge of the drop, and the bay's corner has moved back; the few px left at ragged corners such as (1459, 1022) do not show"},
{"id":"F004","status":"fixed","why":"wall-17, wall-18 and wall-19 end in points on the lines beside them, and both tunnel mouths stay open"},
{"id":"F005","status":"open","why":"exits.json is still empty and the two zone markers are still off the floor; the editors have to decide"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r1 of map 30/1

All 39 cells of this review looked at. F001 to F004 are fixed and there is no new finding.

## For the editors

- **F005, exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. Are they exits of this map, and where do they belong?

## Unsure, as in r0

- **Small islands.** The data has no walkable floor on them, and they are drawn with full lines. If players cannot get there, F-03 asks for paler lines.
- **West islet** (islet-west). It is only on the game map, which fills it as land. Here it has a pale outline and no floor (S-02, F-04).
- **North-east scrap** at (1508, 868), about 175 square yalms at the data's edge, is left out, as nothing leads to it.

## The tools' lists

- **lint**: 11 loose ends, all open ends in the north where the data stops.
- **reach**: 21 islands, all meant. The new one is the upper half of the north valley.
- **drops**: 128 beside walked floor, down from 177. No drawn floor reaches far over the edge any more: the largest patch outside the walkable data is about 40 square px.
""")
