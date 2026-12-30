import json
d={"format":"remapster-review-delta/1",
"summary":"The map reads well and follows its original as it is now; what changed there is carried over. One way is drawn too far: at I-9 a fence closes the way south from rock to rock, but the map shows it open and draws the ground behind it to y 1216. The other gone exits stand as drawn.",
"remarks":{},
"coverage":{
"S1":"Mouth of the F-6 tunnel, new rocks and closed end stand as drawn; walls join. In 3D the mouth is open between the rocks. An unseen wall of 2.2 yalm at (762,728) stops only people coming from the north-west, out of the tunnel, so the way in stays; see the report.",
"S2":"The K-6 cave ends blind with a dashed line at its north end, open to the beach. The unseen wall at (1382,808) is short and at the side of the mouth, not across it. Fine.",
"S3":"The D-7 way is closed at the new rocks, about (559,853), with nothing behind. Fine.",
"S4":"The F-10 cave and its exit are gone, the cliff runs down to the shore and joins. wall-t47443 is pale as in the original, so that change is carried over, its lower end reaches the shore line.",
"S5":"The end at (1158,1216) is closed, but the fence at y 1104 already closes the way further north and is not drawn: raised.",
"whole":"Compared with the original, the game map, the texture and the walkable floor: coast, islets, roads, hills, landmarks and names are the same, no exit label or arrow is left. Only the I-9 way behind the fence differs from what people can reach: raised."},
"new":[{"role":"cartographer","cell":"I-9/b1","box":[1130,1098,1196,1218],"ids":["wall-tb7e8e","wall-tdef4f","floor-1"],"severity":"medium","category":"wrong","title":"The I-9 way is open where a fence closes it",
"text":"The map shows open floor through the gate at about (1151,1104) and on to a dead end at (1158,1216). In 3D, from (1151,1095) looking south and from (1151,1112) looking north, a plank fence with posts stands across the whole way under the gate, without a gap, from about (1144,1104) to (1157,1104), with rock on both sides. The data agrees: barriers.geojson has a barrier right across at y 1104, and in reachable.geojson the simulated walker, started south of the fence, gets round the whole way behind it but never north of y 1103. Only walkable.geojson runs on under the fence, and it is known to run across barriers; the handoffs i9-way-closed and i9-fence rely on it alone. The fence is not in the table of differences, but the exit it served is gone here, and a gate with no exit behind it is a wall line at the gate (E-01). Remark gone-exit-i9 asks for the wall where the player really stops. Right: one line closes the way along the fence at y 1104, joined to wall-tb7e8e at about (1132,1104) and to the east wall at about (1160,1105). South of it floor-1, the rest of wall-tb7e8e and wall-tdef4f go, with nothing paler in their place (E-11). If you know that people can pass the fence, say how you can tell. Also in: I-10."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 40/0, Dynamis - Buburimu (fourth loop, regeneration ticket #210)

One new finding, medium, for the cartographer: at I-9 a fence closes the way at y 1104, but the map draws it open and runs on behind it to y 1216. F001 and F002 stay fixed. The five spots and the whole map beside its original show nothing else.

Earlier reviews let the I-9 way stand because the walkable floor runs on under the fence. This review looked at the barriers and the reachable floor too, and both end at the fence.

## Routes

The first review of an alternate walks only near its spots.

- Main floor by I-8 to the south gate, I-9: open on the map, closed by a fence in the data. Raised.
- Outpost, E-7, to the end of the way at D-7: closed at the new rocks. Clear.
- F-7 by F-6 to the tunnel mouth and its end in F-5: a dead end, closed by a dashed line. In 3D the mouth is open. Doubt below.
- Beach at K-7 to the sea cave at K-6: a blind cave. Clear, with the doubt below.
- Khoonta Dunes, G-9, to the headland and shore at F-10: the cave is gone, the cliff closes to the shore. Clear.

## What I am unsure of

- **The fence at I-9.** It is about a yalm high, and nobody tried it in the game for this review. The walker started south of it, at a point set by hand, so it was tried from that side only. The table of differences does not list the fence, so the original should have it too, though people pass there to Mhaura; it may have a door that opens there. An editor who knows the zone can settle it.
- **The tunnel at F-6.** The walkable floor ends at the mouth, and stops.geojson has an unseen wall there, (761,728) to (763,727). By the data it stops only people who come out of the tunnel, so I did not raise it. If it stops people going in too, the tunnel goes and a wall closes the mouth.
- **The sea cave at K-6.** The walkable floor is only a small piece at its mouth, not joined to the beach. In earlier 3D views the cave was open, so it stays.

## What the tools flag and I let stand

- reach, doors, labels, leaders, decor-check, lint: nothing but what the approved original has too.
- drops: 17 beside walked floor are not in the original's list, the tallest 1.3 yalm and all short. I read the list and cropped only the one at the new rocks of F-6, about (761,741). I raised none.
""")
