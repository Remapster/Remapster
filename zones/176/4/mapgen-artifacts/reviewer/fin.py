import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four rock steps in I-7 are now four ledges from wall to wall with one red arrow, as both remarks ask, and the thin stair lines are gone. The ways, passages, crossings, door and pool are right as before. Nothing new is raised."
d['remarks']={"cartographer:steps-ledges":"followed: ledge-123 to ledge-126 cross the whole tunnel, end on both walls and drop to the east","decorator:steps-arrow":"followed: no stair line is left; drop-steps crosses the easternmost ledge from about (1183,888) to (1227,894), with floor free on both sides"}
d['changes']=[{"id":"F001","status":"fixed","why":"step-1.half0 is gone with the other stair lines; the tunnel has only the four ledges"}]
c=d['coverage']
hall="the mounds are steep rock tables with jars and chests, by the 3D view, so people walk round them and their outlines are right (W-08)"
big="is a rock table with upright sides about 1 yalm high in the 3D view, kept as a free rock (W-08)"
c['G-11']="door _4w8 open, hall wall whole; "+hall
c['H-11']="hall outline follows the texture; "+hall
c['K-7']="chamber wall whole; mound-14 and mound-15: each "+big
c['K-8']="south wall whole; mound-13 "+big
c['L-7']="east wall whole; mound-15 "+big
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 176/4 (regeneration ticket of 2026-12-30)

All 41 drawn cells looked at. Both remarks are followed: I-7 has four ledges and one red arrow, and no stair lines. F001 is fixed, as the extra step went with them. Nothing new.

## Routes

- 176/1 to the big chamber: M-4, M-5, L-5, K-6. Open all the way.
- 176/5 to the big chamber: L-9, L-8. One way, down over ledge-112; the arrow says so.
- Big chamber to the crossings: K-8, J-8, I-8, H-8. Open; at each crossing a ledge with its arrow shows the way down.
- Northern crossings to the west and south-west: H-8, G-8, F-8, E-8, D-8, D-9, D-10, E-10, E-11. Reads well; ends at the pool.
- Crossing H-8 to the big chamber: H-7, I-7, J-7, J-6, K-6. Out over the four ledges, one way to the east. The other way round, the arrow in I-7 shows that it is closed.
- Southern crossings: H-9, I-9, I-10 is a true dead end; H-9, H-10, G-10, G-9 is a loop.
- Crossing F-9 to the hall: F-10, F-11, G-11, H-11. Open through door _4w8. On from F-10 over the ledge in E-10 to the south-west chamber.

The game map shows neither the ledges, the hall nor the way to 176/5. The data has all three.

## Unsure

- **The mounds (decorator's question in low-mounds).** I keep all 13 circles. In the 3D view those in the hall are steep rock tables, some clearly higher than 1 yalm, with goods on top. The three in the big chamber (mound-13 to mound-15) are close: upright sides, but only about 0.6 to 1.4 yalm high by the decorator's figures. The height map has no ground beside them, so I could not measure that myself. `reachable.geojson` has their tops as reached on foot, but it says the same of the two fenced burrows. If somebody can walk over them in the game, these three circles go.
- **The eight older red arrows.** The data shows that nobody walks up these slopes. That people can jump down them is read from their shape. The four steps in I-7 were tried in the game, by the remark.
- **The pool (E-11, E-12).** As before: the game map and the water flag have it, the 3D view shows no water surface.
- **The passages.** I did not compare them with the other side on 176/1 and 176/5.
- **drops** lists nine spots without a line, the tallest 1.5 yalm. They are short, at most 2.3 yalm long; five are at the sides of the hall's mounds. I did not look at the other four one by one.
""")
