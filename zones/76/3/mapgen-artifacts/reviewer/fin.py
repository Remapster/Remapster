import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All three findings of the zone review are put right: the six teleporter platforms are a square with a disc, the two flights of stairs lie only over their steps, and the cross-shaped wall stands in the centre chamber. The rest of the map is as it was, every way is open, and no new fault was found."
d["changes"]=[
{"id":"F001","status":"fixed","why":"All six are a 20 by 20 px square with a disc of radius 6, rm-s-decoration, no fill, on the same centres. At (960,768) the square and disc lie on those in the texture and the height map."},
{"id":"F002","status":"fixed","why":"Both flights run from x 1018 to 1030, over the steps the texture shows, and no longer touch the walls. Their y positions still fit the climb."},
{"id":"F003","status":"fixed","why":"wall-1 and wall-2 are drawn as asked and cross at (1024,1088), between the columns. The 3D view shows solid panels there. The way round them to all four doorways is open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 76/3 after the zone review, Silver Sea Remnants

F001, F002 and F003 are fixed. No new findings. All 25 cells were looked at.

What the checks print, and why none of it is a finding:

- lint: four free ends, all of wall-1 and wall-2, the cross in the Centre Chamber. They stop at columns, which are not drawn (handoff centre-cross).
- reach: the one island is the whole map, which has no exit (handoff no-exits).
- drops: 128 without a line, the tallest 1.5 yalm, as in the review before. They are the feet of columns along the walls (W-05, W-08).

Unsure of:

- The cross in the Centre Chamber (H-8, H-9) rests on the 3D view: the game map, the texture and the heights do not show it, and the walkable floor in the data has no gap there. The panels look solid. The review before this one left it open for an editor; the zone review settled it by 76/1.
- F001 to F003 compare this map with others of the zone. This folder has only 76/3, so the drawing was checked against the values the findings give, not against the other maps.
- The parts 4 yalm higher hardly differ in tone, which H-01 allows on a map with little height.
""")
