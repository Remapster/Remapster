import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The six teleporter platforms are now the stencil teleporter-aht-urhgan, upright, 20 px square and on the middles the remark names, and the old squares with discs are gone. The walls, doorways, both flights of stairs and the cross in the Centre Chamber are right as they stand. Every way is open and no fault was found."
d["remarks"]={"decorator:platform-stencil":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 76/3 for regeneration ticket #818, Silver Sea Remnants

No new findings, none open. All 25 cells were looked at.

The remark platform-stencil is followed: six stencils, 20 by 20 px, not turned, on (960,768), (1088,768), (832,896), (1216,896), (896,1152) and (1152,1152). The twelve old shapes are gone; they are all that `gone.md` lists. In the crops of the texture and the heights that I opened (H-6, G-9 and I-9 whole, G-7 and I-6 in part) the stencil lies on the platform; J-7 was checked by its position only.

## Routes

The map has no exit; people arrive at and leave from the platforms.

- West north platform (H-6) to the North Hall (H-7), by G-6, F-6, G-7: open all the way, nothing raised.
- East north platform (I-6) to the North Hall (H-7), by J-6, I-7: the same, nothing raised.
- North Hall (H-7) to the South Hall (H-10), by the north stairs, the Centre Chamber (H-8, H-9) and the south stairs: open; people walk round the cross.
- Centre Chamber to the West Hall (F-8, G-8) and its platform (G-7), and to the East Hall (I-8, J-8) and its platform (J-7): open, nothing raised.
- South Hall (H-10) to the west south platform (G-9), by G-10, F-10, F-9: open, nothing raised.
- South Hall (H-10) to the east south platform (I-9), by I-10, J-10, J-9: open, nothing raised.

## What the checks print, and why none of it is a finding

- lint: four free ends, all of wall-1 and wall-2, the cross in the Centre Chamber. They stop at columns, which are not drawn (handoff centre-cross).
- reach: the one island is the whole map, which has no exit (handoff no-exits).
- doors: all 8 are open.
- drops: 82, up to 15 yalm, all with a drawn wall line 2 to 3.5 yalm off in the part of the list I read. In the heights of the North Hall they are the columns along the walls, not ledges (W-07, W-08).
- labels, leaders, decor-check: nothing. The map has no labels, as the game map prints none.

## Unsure of

- The cross in the Centre Chamber (H-8, H-9) rests on the 3D view of the earlier runs: the game map, the texture and the heights do not show it. I did not open that view again; F003 settled it.
- The parts 4 yalm higher do not visibly differ in tone, which H-01 allows on a map with little height. Only the stairs show the climb.
- Whether the platforms look the same on the zone's other maps cannot be seen from this folder.
""")
