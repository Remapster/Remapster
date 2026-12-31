import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both changes from master and both remarks are in the map: the south-west passage has solid sides, the thirteen pools have the pond colour, and the giant clam is the stencil. All ways are open, the four pits are closed and filled, and nothing new is wrong."
d["remarks"]={"decorator:pools-pond-colour":"followed","decorator:giant-clam-stencil":"followed"}
d["new"]=[]
d["changes"]=[
{"id":"F003","status":"fixed","why":"floor-3 has data-covered=\"no\" and its sides are solid and fade out, like those of floor-4, floor-5 and floor-6"},
{"id":"F004","status":"fixed","why":"all thirteen pools have rm-f-pond and show greener on the map; their shapes meet the shore lines and the thin edges are there"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review 0, map 173/3 (ticket #772)

No new finding. F003 and F004 are fixed, and both remarks are followed. The change from master, solid sides at the south-west passage, is in the finished map.

## Routes

- South-west passage (F-10) to the west chamber, by F-9: open. The passage's sides are solid now.
- West chamber to the middle chamber, by E-8, F-8, G-8, G-7: open, the pools leave room to walk.
- Middle chamber to the south passage, by H-8, H-9: open.
- Middle chamber to the north-east chamber, by H-7, I-7, J-7, K-7, K-6: open. The way runs between the two pits; the clam and three pools stand in the last chamber, which is a dead end on the game map too.
- South passage of the lower tunnel (I-9) to the east passage (L-8), by I-8, J-8, K-8: open. The way runs between the two pits and between the shelves.
- The upper and the lower tunnel do not meet on this map; the game map shows the same.

## What I am unsure of

- The south coral shelf in K-8, about (1348,1048): the data calls it out of reach. Its front is a step of 1.1 to 1.3 yalm, but behind the rock column wall-16 the ground climbs gently, from 5.2 to 7.2 yalm over about 4 yalm. I left it as floor with an open west end. Only a try in the game would settle it.
- data-pit or data-hole: still data-pit. The data now has unseen walls along all four pits, which fits a pit nobody falls into.
- Ponds: that cave pools count as ponds is a reading of S-03; the remark pools-pond-colour says the same, an editor has not.

## Looked at and found fine

- The free ends of ledge-5 and ledge-6: the rock slopes up beside them.
- Door _4t1: the giant clam itself, free on the floor.
- The two drops with no line, 1.2 yalm, at (1153,877) and (1407,1043): the sloping foot of the wall. I took this from the last review; nothing drawn there has changed.
- A rock of about 7 px at (757,1206), close to the wall: too small for an outline (W-08).
- The clam in gone.md: the old circle, replaced on purpose.
""")
