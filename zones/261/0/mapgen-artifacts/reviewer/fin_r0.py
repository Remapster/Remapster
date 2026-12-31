import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, clearings, beaches and coast follow the ground and the game map, and every exit is open. All woods are of tree-adoulin, the banner of Adoulin stands on empty paper near the road to it, and two wall lines close the way into the north glade. Two low blemishes are left: the stencil of the giant tree and the pale south coast."
d['remarks']={"cartographer:arena-closed":"followed: wall-31 at y 738 and wall-32 at y 766 run from wall-3 to wall-3 with no gap and nothing poking out; the glade and the way between the lines keep full strength, with no arrow and no exit there"}
d['new']=[{"role":"decorator","cell":"H-5/a3","box":[931,619,995,678],"ids":["giant-tree"],"severity":"low","category":"design",
"title":"The giant tree is a stencil that is not for Ulbuka",
"text":"giant-tree uses rm-canopy. The stencil gallery gives that one to jungle trees outside Elshimo and Ulbuka, and rm-tree-adoulin to the forests of Ulbuka, where this zone lies. All woods here are of tree-adoulin now, so this one tree looks as if it came from another map. Its wide crown also hides about 15 px of the glade's north wall, wall-3. Right is: rm-tree-adoulin in its own size, with its foot where the trunk stands now, about (963, 673), on the floor of the glade. The tree itself stays, as it is there in the game."}]
d['changes']=[{"id":"F003","status":"open","why":"Still so in this drawing: wall-26 turns pale right from the beach at about (1325, 1260), not only near its open end at (1402, 1313), and the water beside it pales too. The north coast wall-23 does the same over its last 100 px in L-7. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Ceizak Battlegrounds (261/0), regeneration ticket

I looked at all 44 cells. Nothing is medium or worse. There is one new low finding for the decorator (the stencil of the giant tree), and F003, low, for compose, is still there.

- **Woods:** all 15 wood outlines are of tree-adoulin. The ten single trees are rm-tree, as the game map draws them unlike its woods.
- **Banner:** the banner of Adoulin stands at full size on empty paper, north of the road to Western Adoulin. `svgq.py banner` says it covers nothing.
- **arena-closed:** followed, both lines join wall-3 at both ends.

## Routes

- Yahse Hunting Grounds, west (F-5) to the west cave to Sih Gates (E-10): F-6, F-7, E-7, E-8, F-8, E-9, F-9, F-10. Open all the way, the ring round the mound too.
- Yahse Hunting Grounds, west, to the middle way (H-5): F-6, F-7, G-7, H-7, H-6. Open.
- Middle way to the north glade (G-5): H-6. Closed by wall-32 and wall-31, as arena-closed asks. The map does not say why the way is closed; the remark settles it.
- Middle way to the camp clearing (I-7): I-6, H-7. Open, the clearing is a dead end.
- Middle way to the south cave to Sih Gates (H-11): H-7, G-8, G-9, H-10, G-10, G-11. Open, the cave's mouth has no line across.
- Crossing in G-9 to the beaches (J-8, J-9, J-10): H-9, H-8, I-8, I-9. Open. The heights show a smooth slope from the ways down to the sand, with steps of 1.1 yalms at most, so no ledge is missing.
- Yahse Hunting Grounds, east (J-5) to Western Adoulin (L-7): J-6, J-7, K-7. Open between the two gate towers.
- East exit to the south-east dead ends (I-10, I-11): J-7, J-8, J-9, I-10. Open, each dead end is closed.

## What I am unsure of

- **The giant tree.** The gallery's words on use are clear, but tree-adoulin is smaller than rm-canopy, so the tree would look less like a giant. The editors may prefer the large one.
- **F003.** I judge it by the picture and do not know which step of compose makes the fade. It may be meant for open ends.
- **The south-middle wood (H-10).** It stops short of the south-east tip that the game map gives it. I accept the decorator's reason, that the crowns find no room between the walls.

## Looked at and left

- lint: the loose ends of wall-23 and wall-26 are where the data ends.
- doors: the five with no line stand in open ways, at the four rieve barriers and before the gate to Western Adoulin (handoff rieve-doors).
- drops: the tallest listed are tree trunks and roots on the banks behind the drawn walls. I did not look at each of the 353. The two drops of the brief (F-7, J-9) are on those banks too.
- Ground out of reach: the large parts of the brief are the banks behind the walls, drawn as land with woods and palms. The two mounds are closed outlines with no floor.
- decor-check: the gate towers stand on the side walls on purpose; the road between them is open.
- stops: the unseen walls lie in the three bays, along or just past the shore line.
""")
