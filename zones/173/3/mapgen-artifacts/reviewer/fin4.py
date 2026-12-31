import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["F-10"]="the south-west passage is open, solid sides that fade out"
d["summary"]="The change from master is in the map: the four hollows in J-7 and J-8 are ponds in the pond colour, filled up to their closed wall lines, with no brown, no mark and no floor inside. Shapes and place of the lines are kept, all ways are open, and nothing new is wrong."
d["remarks"]={"cartographer:hollows-with-water":"followed: no data-pit on ledge-1 to ledge-4, the closed lines stay as edges, hollow-1 to hollow-4 fill them with rm-f-pond, and the handoff takes the dry pits back"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review 0, map 173/3 (ticket #1400)

No new finding, and none was open. The remark hollows-with-water is followed: the four hollows at J-7 and J-8 are ponds up to their closed wall lines, with no brown fill left.

## Routes

- South-west passage (F-10) to the west chamber, by F-9: open.
- West chamber to the middle chamber, by E-8, F-8, G-8, G-7: open, the ponds leave room to walk.
- Middle chamber to the south passage, by H-8, H-9: open.
- Middle chamber to the north-east chamber, by H-7, I-7, J-7, K-7, K-6: open. The way runs between the two ponds of J-7; the last chamber is a dead end on the game map too.
- South passage of the lower tunnel (I-9) to the east passage (L-8), by I-8, J-8, K-8: open. The way runs between the two ponds of J-8 and between the shelves.
- The upper and the lower tunnel do not meet on this map; the game map shows the same.

## What I am unsure of

- The south coral shelf in K-8, about (1348,1048): the data calls it out of reach, but at its west end the ground climbs gently, from 4.9 to 7.2 yalm over about 6 yalm. I left it as floor. The cartographer's handoff calls its east end the open one. Only a try in the game would settle it.
- The two ponds in J-8 rest on the floor data and the remark: the remark says that only those in J-7 were looked at in the game.

## Looked at and found fine

- The four deep ponds have a thick wall line, the shallow pools a thin edge: the remark keeps the wall line.
- The two small patches of deep water at (1286,845) and (1274,1075): under the rock behind the wall, left out (handoff hollow-ponds).
- The free ends of ledge-5 and ledge-6: the rock slopes up beside them.
- Door _4t1: the giant clam itself, free on the floor.
- The barrier the brief lists at (1444,784) in K-6: the foot of the chamber wall, which is drawn.
- Two drops with no line, 1.2 yalm, at (1153,877) and (1407,1043): the sloping foot of the wall. I took this from the earlier reviews and did not measure them again.
- A rock of about 7 px at (757,1206), close to the wall: too small for an outline (W-08). Also taken from the last review.
""")
