import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"].update({
"J-11":"F001 still there: dark stubs at the crossing; the heap in the upper way has no wall line, see the finding; pale way beyond open at the data edge, meant",
"K-10":"corner of the unreached low way, paler, joined",
"K-11":"end of the unreached low way, paler, open where the data stops, meant"})
d["summary"]="The map is drawn as at the last review, and compose alone ran: none of the four ways that rubble closes has its wall line yet, and the dark stubs at the south crossing are still there. The rest is clean, every reached spot can be walked to, and the fallen slab in the north way rightly has no line. The front of the low platform in the great hall has a line that the newer part of W-05 leaves out."
d["new"]=[
{"role":"cartographer","cell":"J-6/b4","box":[1134,686,1300,1368],
"ids":["wall-t61316","wall-t27fa1","wall-tc143d","wall-t1433e","wall-tdc1f6","wall-tb5a47"],
"severity":"medium","category":"missing","title":"Four ways closed by rubble have no wall line",
"text":"E-01: a heap of rocks that fills a way from side to side is a wall line. At four places the lines only turn paler at the heap and the way looks open. The texture, the 3D view and the end of the reached floor show each way filled. Draw a full-strength line (rm-s-wall_built, no data-unreached) from side wall to side wall at each. "
"1) J-6, upper way: from (1267, 819) to (1293, 819), where wall-t61316 and wall-t27fa1 end; the reached floor stops at about y 822. "
"2) I-10, foot of the stairs: from (1139, 1325) to (1165, 1325), where wall-t1433e and wall-tdc1f6 end; the reached floor stops at y 1325. "
"3) J-5, low way under the north crossing: the heap lies from about x 1264 to 1298, the reached floor runs into it up to x 1289, and a chest stands at (1273, 700), so the line belongs at the far side: from (1293, 691) to (1293, 717), along the edge of the upper way, over the pale wall-tc143d there. Put it on walls, as a dashed line under the upper way would not read as closed. "
"4) J-11, upper way at the south crossing: the heap lies from about y 1335 to 1362, the reached floor runs up to y 1353, and a chest stands at (1279, 1330). Let wall-tdc1f6 and wall-tb5a47 run on to y 1363 and close them there, from (1267, 1363) to (1293, 1363). That also cures the stubs of F001. "
"The floor and the paler lines behind each stay as they are (F-03). The fallen slab at (815, 832) in F-6 and F-7 leaves the way open and gets no line. Also in: J-5, I-10, J-11."},
{"role":"cartographer","cell":"L-8/b2","box":[1520,944,1534,1104],"ids":["ledge-1","ledge-2","ledge-3"],
"severity":"low","category":"design","title":"The low platform in the great hall has a wall line",
"text":"ledge-1, ledge-2 and ledge-3 draw the front of the platform as strongly as a wall. It is 1.0 yalm high (floor at -1.0 before it, 0.0 on it), and the game map draws nothing there. W-05 (2026-12-30) gives a platform up to about 1.5 yalms a line only where the game map draws one. Right: plain floor without these three lines; the short stairs at (1537, 970) and (1537, 1078) still show the step. The platform is of stone and the rule begins with a wooden stage: if you read it as wood only, say so in your reply. The ledge in the store room (F-8) is 2 yalms high and stays. Also in: L-7, L-9."}]
d["changes"]=[{"id":"F001","status":"open","why":"Looked at again at zoom 5: the dark stubs at (1264, 1357) and (1296, 1357) and the round blob at (1139, 1325) are still there, as the drawing has not changed. Let wall-tdc1f6 and wall-tb5a47 run past the low way to y 1363 as plain lines, and start the paler wall-t61a41 and wall-413 there. The line across at (1139, 1325) to (1165, 1325), asked for in the new finding on the rubble, takes care of the blob."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 28/2, Sacrarium (ticket on rubble)

All 49 cells were looked at. The map does not have what the ticket asks for: only compose ran, and the drawing is the old one. For the cartographer: one medium finding (four ways closed by rubble have no wall line), one low finding (line along the low platform in the great hall), and F001, still open.

## The ticket, place by place

- (1280, 700) J-5, (1280, 812) J-6, (1152, 1330) I-10, (1280, 1345) J-11: rocks fill the way, no line across. Raised as one finding, with the two ends of each line.
- (815, 832) F-6 and F-7, the fallen slab: about 9 px of reached floor stay free. No line, rightly.
- F001, the two dark stubs in J-11: still there.

## Routes

- Passage E-7 to the three north halls, by E-6, F-6, G-6, H-6: clear; the slab in F-6 and F-7 leaves the way open.
- North way to the store room and the inner hall, by F-7, F-8, G-8, H-8, H-9: clear, all doors open.
- North junction I-6 and I-7 to the low way, by I-6, I-5, J-5: looks open under the crossing, but the heap closes it. Raised.
- North junction to the upper way, by J-6: looks open at the rocks, but is closed. Raised.
- North junction to the great hall, by I-8, J-8, K-8, L-8, and back by K-9, J-9, I-9: clear; the platform's front reads as a wall. Raised as low.
- Passage E-9 to the three south halls, by E-10, F-10, G-10, H-10: clear.
- South junction I-9 and I-10 to the low way: looks open at the rocks, but is closed. Raised.
- South junction to the upper way, by J-9, J-10, J-11: looks open at the crossing, but the heap closes it. Raised.

## Looked at and left as it is

- `svgq doors` reports _0rw and _0su as walled. They are 1 px boxes in the frames of the rock doors, not ways through.
- `svgq lint` lists 18 gaps, all at doors that are open at 16 px. Its 6 loose ends are where the data of the unreached ways stops.
- `measure drops` lists two: one is part of the drawn ledge in the store room, the other is the fallen slab.

## Unsure

- **Line at the north crossing (J-5).** The heap lies under the upper way. I asked for a full line along the far edge of the upper way, x 1293, so that the chest at (1273, 700) stays in front of it. A line at x 1280, as the ticket's point has it, would be dashed under the upper way and hard to read.
- **Platform in the great hall.** W-05 names a wooden stage, hut floor or platform. This platform is of stone, so an editor may want to keep its line.
- **Ends of the unreached ways.** They stop open and square at the edge of the data, at (1312, 606), (1376, 672), (1376, 1376) and (1312, 1440). E-01 has the wall open at the data's edge, but a wall line where the ground itself ends. The data does not tell which it is here.
- **Height tone.** The low ways lie at about -8 yalms and the upper ways at about 8, and the floor has one tone. The crossings still read by their lines.
- **Inner hall and south way (H-9).** Their walls lie 6 px apart. R-01 asks for 8 px between two rooms; this is a hall beside a way, so I raised nothing.
- **Two wooden double doors** show in 3D at the back corners of the great hall. Neither the brief nor the game map has them. I took them for scenery and did not see what lies behind.
""")
