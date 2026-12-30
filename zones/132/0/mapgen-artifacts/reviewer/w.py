import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows Abyssea - La Theine as its data has it: the crag, the cave mouths, the tunnels and the ways out to the east and south are gone, and the way north ends in a closed bay. The two trees at L-7 now stand clear of the road. No findings."
d['remarks']={"decorator:maw-marker-place-open-question":"followed: nothing is drawn for the marker at 620,358, and the wall stays at the foot of the rock"}
c=d['coverage']
c['S2']="both gorge tips meet in a point, the tunnel between them is gone. The ledge gap at 1244,789 stays, as on the original: a grass slope climbs there in 3D"
c.update({
"S7":"the gorge tip at J-7 is closed; tree-27 and tree-28 stand south of the road, their crowns clear of it",
"S8":"the crag, its chains and its name are gone, open grass is left; the wall of the bay runs on without a break",
"S9":"tree-28 stands between the road and the rock and touches neither",
"S10":"the east bay is closed all round and fits the game map; the road ends in the open, as its track does in the texture",
"S11":"the way out to the east is gone: no floor, wall or name is left behind the closed bay",
"S12":"the gorge tip is closed and the cave name is gone. The ledge gap at 1034,1215 to 1042,1213 stays, as on the original: a narrow grass way climbs there in 3D",
"S13":"the south-west tip of the gorge is closed, nothing is left of the tunnel",
"S14":"the south bay is closed by one wall that joins both sides; the road ends before it, nothing is drawn behind",
"whole":"beside the original, the game map and the texture map nothing else differs: the same rocks, ledges, ponds and roads. No exit is left, so there is no exit name or arrow. The one label is clear"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 132/0, Abyssea - La Theine

No findings. I looked at all 14 spots and at the whole map beside its original, the game map and the texture map.

## What I am unsure of

- **Gap in the ledge at H-9 (1034,1215 to 1042,1213).** It stays open, as on the original: in 3D a narrow grass way climbs between the rocks. But the height map has steps of about 5.5 yalms at x 1040 to 1044, right beside it. W-05 asks for a smooth slope from top to foot, and only a try in the game would settle it.
- **Low ruined walls at H-9 (1000,1160 to 1064,1186).** From the last run, not looked at again: about 1.3 to 2.6 yalms high, drawn neither here nor on the original or the game map.
- **The marker maw_abyssea_right (620,358)** lies on rock. Akaden's remark leaves its place open and asks for nothing; the map draws nothing for it.
- **The Ephemere.** This zone's game map prints no names. The name is kept from the original, and nothing here confirms it.

## Routes

This map has no exits, so the routes start in the bays where the ways out were.

- North bay E-3 to the east bay M-7, by D-4, E-5, E-7, F-8, H-9, J-9, J-8, K-7: open all the way. The road can be followed from D-4 to L-7.
- East bay M-7 to the south bay I-12, by K-7, J-8, K-9, K-10, J-11: open. Both bays read as closed.
- I-6 to the low ground at J-6, by the gap at 1244,789: open. Cleared up: a grass slope in 3D, with no step at y 792.
- H-9 to the low ground at H-10, by the gap at 1038,1214: open, see above.
- The closed gorges at J-6, K-6 and H-10: people can only drop in. Their tunnels are gone in the game, so this is meant.

## The checks

- lint: two loose ends that it does not find on the original, ledge-tae128 and ledge-t0554a. Both are at the two gaps above, and the original has the same gaps.
- reach: three closed gorges, all meant; five more places are the original's.
- doors, labels, decor: nothing. leaders: only the one the original has too.
- drops: 749 beside walked floor with no line. The data counts the rock round the plateau as walked floor. I read only the tallest 28 and measured those at the two gaps.
""")
