import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is a closed piece that is easy to follow: the north hall, the long stairs, the main hall and the round chamber. Walls, stairs, tones, trees and pointed stones agree with the data and the 3D view, and nothing blocks a way. One small point is left: bare earth at the edge has the colour of the laid floor."
d["coverage"]["I-11"]+="; the earth there has the laid floor's colour, raised"
d["coverage"]["J-10"]="rim and natural edge right; obelisk-e and -ne where the stones stand"
d["coverage"]["J-11"]="the rim passes into the natural edge at (1230,1349) without a gap"
d["new"]=[{"role":"cartographer","cell":"I-11/d1","box":[1155,1335,1230,1405],"ids":["floor-1","wall-ta13bb","wall-2","wall-t5aed4"],"severity":"low","category":"design",
"title":"Bare earth at the broken edges has the laid floor's colour",
"text":"Where the paving has broken away to bare earth, the edge is drawn as natural (wall-ta13bb, wall-2, wall-t5aed4), but floor-1 beside it is laid floor throughout. F-01 has the floor colour follow the ground, and the texture map shows pale earth there: about 70 by 70 px at wall-ta13bb, and similar pieces at wall-2 (about 1045,611 to 1101,680) and wall-t5aed4 (about 820,1205 to 885,1277). Right would be a simple piece of rm-f-floor_field at each of these three edges, cut out of floor-1, with no line between the two. The small patches inside the halls, away from the edge, can stay as they are. Also in: H-5, I-5, I-10, J-11, F-10, G-10."}]
json.dump(d,open(p,"w"),indent=1)
open('out/report.md','w').write("""# Review r0, map 182/102

One finding, low, for the cartographer: the bare earth at the three broken edges has the laid floor's colour (F-01).

## Routes

The map has no exit that leads out and no named place, so the walk started on the north hall.

- North hall to the broken stairs in the east: H-5, I-5, I-6. The line at the end and the stair lines say that it ends; the unseen wall lies there too.
- North hall to the main hall by the long stairs: H-6, G-6, G-7, H-7, G-8. Open all the way; the tone gets lighter as it climbs.
- Main hall to the broken stairs in the north-west: G-8, F-8. Closed at the end, as the data has it.
- Main hall to the alcove in the west: G-9, F-9. Plain dead end.
- Main hall to the bridge stub in the east: G-9, H-9. Closed at the unseen wall. The map alone does not say why it ends, but the data has no way on.
- Main hall to the round chamber: G-10, H-10, I-10, I-11, J-10, J-11. Open; the rim is closed.

There is no game map to lay beside it. The trees and the pointed stones were compared with the 3D view.

## Checks

- lint, doors, labels and leaders: nothing. reach: one closed piece, meant (closed-map); the reason holds.
- decor-check lists the six pointed stones on the wall line: they stand on the rim, so that is right.
- drops: those beside walked floor are the parapet of the round chamber and the feet of the stones, just outside the drawn line.
- The large unreached floor at -31.95 and -49.95 yalm is a flat plane with nothing drawn on it, by the surveyor's handoff; no picture of the halls shows it.

## Unsure

- The east hall with the fountain, far below, is left out. The floor data has nothing there (F-04, T-06), so I agree. An editor who wants it as a part nobody can reach (F-03) would have to say so.
- Whether the earth at the edges is large enough for its own colour. The cartographer left it out on purpose, as it could read as a stain.
""")
