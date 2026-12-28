import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four square halls now have their notches, in floor and wall, and every way is still open. Nothing is left for the cartographer or the decorator. Open are two blemishes that compose makes and the missing name of the way out in the east, which the data has to supply."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"The patches are still there: compose shades as before. Seen again in E-4 and in the other cells of the finding that changed or lie next to a change."},
{"id":"F002","status":"open","why":"All eight ledges still end at full width in map.svg (H-4, K-6, F-7, F-8, I-9, J-9). F-8 was not among this review's cells, but no cell outside the list changed."},
{"id":"F003","status":"open","why":"There is still no label or arrow, and exits.json is still empty. One question is answered: the hand-set marker 'zone' in features.geojson leads to zone 267, so this is an exit and the wall stays open. What is missing is the exit in the data, with the name of zone 267."},
{"id":"F004","status":"fixed","why":"All four square halls (F-6, I-4, K-7, H-9) have a notch in the middle of each side, in floor and wall. In I-4 they follow the heights and the texture, in all four the traced wall. They join their walls, and every opening is as it was. I cannot see 274/2 here, so the likeness to it is for the zone review."},
{"id":"F005","status":"accepted","why":"The cartographer's reason holds. In features.geojson a hand-set marker, drop_a to drop_f, lies at each of the six openings and leads to zone 274, this zone, so people do go on from there. W-11 then asks for a hole; a pit would say there is no way on. Where each one lands is not in this data."},
{"id":"F006","status":"accepted","why":"I measured it again: at x 700 the slab runs from y 215 to 232.5, but the walls stand at y 217 and 230.5, and at y 440 at x 1113 and 1127. That is about 13.5 px between them, as drawn. In the chamber at (928, 404) they stand at x 906 and 950. What lies outside is slab behind the walls, where nobody walks (M-03). If the two maps are to match (Z-01), 274/2 is the one to look at."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 after the zone review, map 274/1 (Outer Ra'Kaznar)

All 46 cells of this review looked at. F004 is fixed, F005 and F006 are accepted with the cartographer's reasons. F001 and F002 (compose) and F003 (data) stay open. No new finding.

## Unsure

- **East gate (F003).** My last report said no file lists an exit there. That was incomplete: the hand-set marker `zone` in `features.geojson` leads to zone 267. The name of that zone is in no file here, so the exit data must bring it.
- **Holes (F005).** That people drop through rests on the hand-set markers. They name this zone, but not the landing place. An editor who knows the game can settle it.
- **Corridor width (F006).** 274/1 is drawn as its walls stand. I cannot see 274/2, so I do not know whether its walls stand further apart or whether it was drawn along the slab. The two maps may still differ.
- **Elevator labels and one-way arrows.** As before: the lifts rest on the mesh name and the markers, the arrows on a step of 3.3 yalm that I take nobody can climb.

## Tool reports

Lint, reach and doors say the same as in the last review; the words on them there still hold. The list of drops with no line is shorter by some; I did not go through it one by one.
""")
