import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All four remarks are followed: the northern hill and the three other hills meet the island's edge, the listed notches are in the coast, and the two pale islands have their new size. The seven jump lines and the key are there and join the right shores. What is left are eight more gaps in the coast of the same kind, where the map still draws floor over a drop."
d["remarks"]={
"cartographer:north-hill-meets-edge":"followed: wall-4 meets the edge at (972,977) and (1044,1008), both shelves keep their floor behind it and have pale edges, the south side is open",
"cartographer:hills-meet-edge":"followed: wall-6 meets the edge from (1288,1010) to (1303,998), wall-7 from (1418,1063) to (1433,1075), wall-8 from (1484,1157) to (1495,1168); their other sides are open",
"cartographer:coast-notches":"followed: every listed place has its rounded notch, without floor and without loose rocks",
"cartographer:two-islands-size":"followed: wall-26 runs from (1262,718) to (1331,788), wall-30 from (1389,876) to (1427,913), both pale"}
c=d["coverage"]
c["G-8"]="Listed notch at (933-951, 996-1014) is in, the lane west of wall-4 is open, the coast can be followed under the key. The gap at (905,1044) is missing, see the new finding."
c["J-8"]+=" The gap at (1228-1240, 1000-1013) is missing, see the new finding."
c["K-8"]="wall-7 and the rim of the bay are one line from (1418,1063) to (1433,1075); the listed notches are in; the shelf wall-23 is pale and clear of the rim. Gaps at (1386,1011), (1460,1013) and (1449,1076) are missing, see the new finding."
c["L-8"]="The listed notches are in, the jump line ends on the east tip. The gap at (1494,1013) is missing, see the new finding."
c["L-9"]="wall-8 and the edge are one line from (1484,1157) to (1495,1168); both listed notches are in. Gaps at (1496,1099) and (1481,1140) are missing, see the new finding."
d["new"]=[{"role":"cartographer","cell":"K-8/b2","box":[896,992,1504,1148],"ids":["wall-1","wall-40","floor-1"],"severity":"medium","category":"correctness",
"title":"eight more gaps in the coast are drawn as floor",
"text":"The handoff coast-more-gaps asks whether the gaps that the remark coast-notches leaves out should become notches too. They should: the remark gives the reason for all of them, such a drop needs a line (W-05) and is too big for a nook to leave out (W-07). At eight places the drawn edge runs 5 to 9 px (6 to 11 yalms) outside the rim where the ground falls 5 to 7 yalms, with only loose rocks in the gap; W-07 lets go only of nooks under 1.5 yalms deep. The game map bends inward at them as well. The rim, measured on the height maps of L0 and L1 together (L1 has a strip of real ground, about -0.9 yalm, that L0 lacks): J-8 (1228,1002), rim at x 1225 on y 1001 and at y 1013 on x 1236, one bend round the corner; K-8 (1386,1011), rim at x 1382, from y 1005 to 1018; K-8 (1460,1013), rim at x 1462 on y 1014; K-8 (1449,1076), rim at y 1078 on x 1450; L-8 (1494,1013), rim at y 1014 on x 1495; L-9 (1496,1099), rim at y 1097 on x 1494; L-9 (1481,1140), rim at x 1478, from y 1133 to 1146; G-8 (905,1044), rim at y 1046 on x 906. Right looks like the notches already drawn: the edge goes in there as a small rounded bend, the floor ends at it, the rocks stay out. The ninth place of the handoff, (917,1032), is only about 3 px off and may stay. Keep the joins of wall-7 and wall-8 with the edge as they are. Also in: G-8, J-8, L-8, L-9."}]
d["changes"]=[
{"id":"F003","status":"open","why":"Looked again: this map's data still has no terrain at the four western islands. wall-36 to wall-39 are pale and agree with the game map. Mending the data or keeping the shapes is the editors' choice."},
{"id":"F005","status":"open","why":"Still so: home point (672,1036) and fount (428,1328) lie in the pale outlines wall-33 and wall-39, which have no floor here. The new jump lines run to pale islands of the zone's other map, which fits the guess that both markers belong to 29/2. The editors decide."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of loop 3, Riverne - Site #B01 (29/1)

The four changed remarks are followed, and the seven jump lines and the key are on the map. One new finding for the cartographer (medium): eight more gaps in the coast, of the same kind as those in coast-notches, are still drawn as floor. F003 and F005 stay open for the editors.

## Routes

The map has no exits or passages in the data, so the walk starts at the ends of the jump lines.

- Key at the northwest tip (946,977) to the west tip (878,1104), by G-8, G-9: open, west of the two hills. The key hides the corner of the coast, but the way beside it can be seen.
- Northwest tip to the north tip (1210,975), by G-8, H-8, I-8: open through the lane between wall-4 and wall-5. No way round the back of the northern hill any more, and the two shelves read as cut off.
- West tip to the southwest end (945,1256), by G-9, G-10: a dead end, closed at the ledge; the pale land beyond says why.
- West tip to the north tip by the south, by G-9, H-9, I-9, I-8: open past the foot of wall-5 and round the brown cleft.
- Round the central plateau, H-9, I-8, I-9: open all round; the brown cleft reads as a drop. No way up is known.
- I-9 to the west cave, I-10, J-10: the gully leads into the dashed cave, blind at its end.
- North tip to the tip at (1330,943), by J-8, K-8: open only south of wall-6, through the lane beside wall-2.
- J-8 to the tip at (1422,977) and the east tip (1554,1040), by K-9, L-9, L-8, K-8: open between wall-7 and wall-8. The rim of the bay and wall-7 read as one line.
- K-9 to the southeast tip (1583,1200), by K-10, L-10, L-9: open south of wall-8 only.
- K-10 to the east cave: open mouth, blind end.
- Coast all round: eight gaps raised (new finding).

Checks: the 15 loose ends are cave mouths and tapered ends in the south; the pieces reach names are meant (islands-in-the-air); the unseen walls all run along drawn edges but one short piece at (1142,1052), beside the cleft, which closes no way.

## Unsure

- **The eight gaps.** The cartographer asked an editor about them. I read the remark's reason as an answer for all of them; an editor may see it otherwise.
- **Markers (F005)** and **the four western islands (F003):** nothing in this folder settles them.
- **Jump lines.** I have no jumps.json here, so I checked that the seven lines and the key are drawn and end on land, not that they are the right seven.
- **Pit fill round the plateau:** kept as settled before; no picture shows what one sees in it.
""")
