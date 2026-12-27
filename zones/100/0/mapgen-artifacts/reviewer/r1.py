import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is ready but for blemishes. Knightwell now has the pond's rounded shore, both ways to Northern San d'Oria have an arrow, and the short lines on the hill necks lie on the rock that blocks. Left are square ends on short walls, which are for compose, and two loose strokes in the south-east."
d['coverage'].update({"F-13":"exit name clear, ridge end closed, arrow above it clear","G-13":"hill at the inner corner of the data is a closed rock now","J-12":"hill at the data's end closed; two loose strokes under the arch, see finding"})
d['changes']=[
{"id":"F001","status":"fixed","why":"A second arrow starts at (1146,656), just past the end of the hall's way, and runs level with the gate's arrow to the one name. The leader of The Kingdom of San d'Oria is clear of it."},
{"id":"F002","status":"fixed","why":"wall-10 and wall-tb0847 reach the far ends of their blocked pieces, and each neck keeps a gap of about 7 px. The other necks were put right the same way."},
{"id":"F003","status":"open","why":"Unchanged: wall-t51787 is square at both ends, wall-tf0c71, wall-tcf844, wall-te13a6 and wall-t98438 at one. It is for compose."},
{"id":"F004","status":"fixed","why":"The cut-out follows the dark water of the texture: round ends, both bulges and the swellings are there and the spikes are gone. Water and edge line follow it without a gap."},
{"id":"F005","status":"fixed","why":"The corner stands at (1040,1424) and the arm ends on the cliff line at x 1040."},
{"id":"F006","status":"fixed","why":"The arrow stands 5 px farther east; both wings are clear of the cliffs."},
{"id":"F007","status":"fixed","why":"Both hills are closed outlines without floor inside, and the barb is gone."}]
d['new']=[{"role":"cartographer","cell":"J-12/c2","box":[1267,1506,1297,1518],"ids":["wall-17","wall-t1087f"],"severity":"low","category":"readability","title":"two loose strokes under the arch read as dashes","text":"wall-17 (1269,1516) to (1276,1510) and wall-t1087f (1288,1508) to (1295,1517) are about 10 px long and touch nothing, as the hillock they belong to is only an arch. With wall-4 and wall-16 they look like a dashed line, which means a covered edge (L-05). The rock that blocks there is real but tiny, and a player just walks round it. Right: leave out these two strokes as small (W-08). wall-4 and wall-16 stay, since each hangs on its hill."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
