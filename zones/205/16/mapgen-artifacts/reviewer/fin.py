import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: every way and passage is open, the two wanted tunnel drops are in, the two ring arrows are gone, and the ring is rightly shut at its west and east dips. One medium fault is left: the two holes at E-10 promise a drop that unseen walls prevent, so they are pits. Two blemishes besides: a bank without its ledge at J-11 and specks where the floor's tone changes."
d['new']=d['new'][:1]+[
{"role":"cartographer","cell":"J-11/c3","box":[1270,1374,1318,1432],"ids":["floor-1"],"severity":"low","category":"missing","title":"The wide bank in the south-east corner at J-11 has no ledge",
"text":"A bank stands in this corner, 1.5 to 2 yalms above the floor of the way (about -17.6 to -18 against -19.4 to -20.1 at its foot) and up to 24 px wide at (1290,1416). W-05 leaves out only shelves up to 10 px wide, and remark tunnel-drop-i11 also speaks only of those. stops.geojson has two drops along it. Right: one rm-s-wall from the east wall at about (1314,1377) by (1303,1379), (1300,1390), (1295,1402), (1285,1412) to about (1274,1408), where the step falls under a yalm; its west end stays open. No arrow, as people find a way back up. The narrow shelves along the other walls here stay without a line."},
{"role":"compose","cell":"H-3/c2","box":[978,364,1012,412],"severity":"low","category":"readability","title":"Round specks where the floor's tone changes","text":"On the climb to the passage the lighter tone does not end in a clean edge: round specks of about 5 px and small angular patches of one shade lie in the other. The height map has small gaps there, which is probably where they come from. They look like stains on the floor. Right: one soft edge from wall to wall, without islands. Also in: D-12, about (440 to 475, 1500 to 1545), and H-13, about (995 to 1035, 1635 to 1670)."}]
f="followed: "
i11=f+"ledge-911 has the given points and runs from wall to wall, the floor is one shape, and the red arrow points east across it at the given place and size"
i4=f+"ledge-910 has the given points and runs from wall to wall, the floor is one shape, and the red arrow points east across it at the given place and size"
d['remarks']={"cartographer:tunnel-drop-i11":i11,"cartographer:tunnel-drop-i4":i4,"decorator:tunnel-drop-i11":i11,"decorator:tunnel-drop-i4":i4,
"decorator:no-drop-ring":f+"both ring arrows are gone and no other was added, ledge-906 is whole, and drop.tunnel-mouth is still there",
"reviewer:tunnel-drop-i11":f+"I raise neither the ledge nor the arrow","reviewer:tunnel-drop-i4":f+"I raise neither the ledge nor the arrow"}
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review of 205/16, Ifrit's Cauldron, r0 of the regeneration

All 48 drawn cells looked at. Three new findings: one medium (E-10, the holes are pits), two low (J-11, a bank without its ledge; H-3, specks in the floor's tone). All feedback is followed.

## What I am unsure of

- **The holes at E-10, for the editors.** That nobody can drop in comes from `stops.geojson`, a simulation. The same kind of wall held in the game at the crater's rim (no-drop-ring), but nobody has tried it here. If people can drop in, the holes were right.
- **The ring's dips at G-8 and I-8.** I judge the new closures right: the ground falls about 5 yalms in 8 px on the north side of each, and an unseen wall is on the south side. The game map also ends the light floor of the ring at both places; the cartographer's note says that it draws the ring whole, which I do not see. Not tried in the game.
- **The pit at I-10.** Its unseen wall has a gap of about 3 yalms at the north tip, and the data says people can fall in there. Nothing leads on from its bottom, so I left it a pit, as F004 settled.
- **The number under the title.** The map says Map #7, the brief says Remapster map 8. The number comes from `zone.json`, so I did not raise it; please look once.
- **The gold of the lava.** As before: M-04 says lava stays ochre, L-01 asks for gold where the game map fills. I kept to F003.
- **Marker homepoint_1 at (887,702).** As before: there is no floor there. The last review saw none in the zone view either; I did not look again.

## Routes

- Map 3 (G-3) to the ring: H-3, I-3, J-3, K-4, J-5, H-5, H-6, H-7. Open; the three pits in the chamber can be walked round. Raised: specks at H-3.
- Map 18, upper (H-4) to the chamber: I-4, J-4. One way, east, by the red arrow; clear.
- Map 18, lower (H-7) to the crater floor: dashed under the ring, out at the terrace, down by the red arrow. No way up from the crater is drawn, and the data has none.
- Map 17 (G-6) to the ring: G-7. Open.
- Map 2 (E-8) to the ring: E-7, F-7, F-8, G-8. Open; the ring goes on north only, the line at the dip reads as shut.
- Map 15 (J-8) to the ring: I-8. The same on the east side.
- Map 5 (C-12) to the ring: D-12, E-12, E-11, over the bridge at E-10, F-9, G-9. Open. Raised: the two holes beside the bridge, and specks at D-12.
- Map 4 (H-14) to the ring: H-13, H-12, H-11, H-10, H-9. Open. Raised: specks at H-13.
- The loop H-11, I-11, J-11, J-10, J-9, I-9: from the west only, by the red arrow; from the ring people can come down to J-11 and must go back the same way. Raised: the bank at J-11.
- The ring to the cave at I-10: a dead end with a pit, closed all round; clear.
- North half to south half of the ring: no way on this map since the dips were closed. See above.

## Flagged by the tools, and fine

- Door _5p4 hangs in mid-air over the crater; there is no wall to open.
- The seven cut-off spots that reach lists are meant: the crater, its terrace, the two side caves, the two nooks at the dips and the tip at I-10.
- Drops with no line: the tallest are the edge of the lava, which its outline marks, and flat floor in the data over the pits that no picture shows. I did not go through the lower ones one by one, but for J-11.
""")
