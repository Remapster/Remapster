import json
cov={
"S1":"wall-111 and wall-112 meet the rock at both ends; gate _2c8 is open; the way to Beaucedine Glacier is open and its arrow starts at the end of the drawn way",
"S2":"the exit z2cl/z2ck mound has its short covered way, open at both ends; the closed gatehouse is only a wall, as nobody can enter it. The arrow of z2ck starts outside the rock wall: finding",
"S3":"the fort wall is whole, gates _2c6 and _2c7 open. The four ramps match the paving and the walkable floor; the gaps between ramp and ledge are walkable slopes, so they are right. Some short walls are cut off square: finding for compose",
"S4":"wall-128 stands where the texture has it, tree.1 is clear of it, ledges as on the original",
"S5":"the free walls 129, 132, 133 and 134 are at their places, the old ones are gone; the mound's exit z2ce has its leader, which crosses one wall and the road",
"S6":"wall-116 meets the rock and wall-117 across gate _2c5, which is open. The lower end of wall-130 and the left end of wall-131 are cut square: in the finding for compose",
"S7":"walls 117 to 120 follow the fort wall of the texture, with the two short spurs; gate _2c4 is open. The leader of z2ca passes through that gate and over the road, crosses only wall-101 and the coast, and can be followed",
"S8":"wall-101 starts at the corner of wall-2, the land behind it is bare paper, tree.7 is clear of the walls",
"S9":"wall-101 has no gate in the data and reaches the rock at K-7; nothing is drawn behind it but the coast. The small pillars of places 26 to 29 are gone and too small to draw. The tunnel in K-7 is still walkable floor and stays",
"S10":"wall-135 and wall-136 match the texture, the old free walls are gone, the mound in E-8 has a closed short way",
"S11":"walls 124 and 125 leave gate _2c9 open; the leader of z2cg crosses one wall and ends in its covered way",
"S12":"the mound in F-7 has a short way closed at its inner end, no exit there in the data",
"S13":"five mounds with their short ways, z2cc and z2cg open, the others closed; the arrow of z2cc lies on no line and shares the label of z2cg, 157 px away",
"S14":"the closed fort in J-7 is a plain square with paper inside, clear of road and tree.11; no name in the data or on the game map, so none is missing",
"S15":"the wall walks, their three ramps and the gates _2c0, _2c1, _2c2 and _2ca match texture and heights, all gates open, wall ends join the rock; the road ends before the fort as in the texture",
"S16":"wall-102 closes the floor at x 1504, where the walkable floor ends; bridge, gatehouses and the ground behind are gone (E-11), the coast is one unbroken line",
"S17":"walls 122 and 123 join the rock on both sides, gate _2c3 is open, the mound's way is closed",
"S18":"the exit z2c6 has its short way, open at both ends; its leader crosses the shore only",
"S19":"gone ground listed, but the bridge still stands in texture and heights and leads to Rolanberry Fields [S]: right to leave as on the original",
"S20":"Artisan Bridge is gone with its name, plain sea here: right, the way is closed",
"S21":"the island's covered way is as on the original; the arrow of z2c8 points at the label it shares with z2c6 and lies on no line",
"S22":"the bridge fades out and the arrow to Rolanberry Fields [S] starts at its end; nothing to change",
"whole":"beside the original the fort walls, the closed east shore and the lost bridge are the changes, all with a reason; roads, trees, coast and names otherwise agree. Of the exit arrows, z2ck and z2c0 start too far from their ways: two findings"}
new=[
{"role":"decorator","cell":"D-7/a2","box":[380,835,570,885],"ids":["exit.zone_line:z2ck"],"severity":"medium","category":"correctness",
"title":"The arrow of exit z2ck starts outside the rock wall, 90 px from its mound",
"text":"The arrow to The Eldieme Necropolis [S] starts at about (469,863), west of the rock wall wall-1 / wall-77, but the exit is the covered way of the mound at (559,847). Nothing joins the two, so it reads as a way out through the rock on the west side. On the original the arrow starts at the end of the covered way. E-05: an arrow starts where the drawn way ends. Right: let the label point to the covered way itself, either with an arrow that starts at its inner end, about (552,840), and crosses the rock wall once, or with a leader from the label into floor-25, as the other mounds have (N-11: one wall crossed). Keep it clear of ledge-15."},
{"role":"decorator","cell":"E-9/c3","box":[545,1140,712,1164],"ids":["exit.zone_line:z2c0"],"severity":"low","category":"correctness",
"title":"The arrow to Jugner Forest [S] starts 60 px past the end of the road",
"text":"The drawn way (floor-3) fades out at about x 705, the arrow starts at x 641. On the original the gap is about 25 px. E-05: the arrow starts where the drawn road ends. Right: a smaller gap, so that the arrow starts at about x 685, with the label moved east by as much."},
{"role":"compose","cell":"F-6/c1","box":[754,640,830,768],"ids":["wall-104","wall-105","wall-106","wall-107","wall-108","wall-130","wall-131"],"severity":"low","category":"design",
"title":"Some short walls end square in the open",
"text":"W-10: a wall line that ends in the open tapers to a point. The free ends of wall-104 at (817,655), wall-105 at (795,713), wall-106 at (787,707) and (787,718), wall-107 at (757,763) and wall-108 at (754,755) and (766,755) are cut off square, while wall-103 and wall-110 beside them taper. Also in: H-6, the lower end of wall-130 at (1022,794) and the left end of wall-131 at (1025,805). The lines themselves are right."}]
json.dump({"format":"remapster-review-delta/1","summary":"The map shows the changes of this zone well: the fort walls with their gates, the four ramps, the closed east shore and the lost Artisan Bridge all match the data. One exit arrow, z2ck in D-7, stands outside the rock wall away from its mound; the rest are blemishes.","remarks":{},"coverage":cov,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 84/0, Batallia Downs [S]

One medium finding (the arrow of exit z2ck), two low ones.

Unsure of:

- The leader of z2ca runs from the mound through gate _2c4 and over the road to its label on the sea. It breaks no rule, but an editor may find the bend odd. No label fits nearer.
- The square wall ends near the ramps: compose may take the gaps for openings, where full width is right. Raised as low for compose.
- The closed fort in J-7 has no name. The data only has a campaign fort marker there.
- The game map still shows Artisan Bridge and the open east shore. The map follows the data and E-11.
""")
