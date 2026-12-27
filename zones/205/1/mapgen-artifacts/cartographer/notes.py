import json
D,R='decorator','reviewer'
b=lambda *v:{"box":list(v)}
h=[
{"id":"pool-ledge","for":[D,R],"text":"The pool in the H-7 chamber lies about 3.4 yalm under its rim on the north and east, so there is a ledge there. Both ends of the line are free on purpose: from the west and south-west people walk down a slope, which has no line. It is no hole and no pit: people walk on its bottom.","applies_to":b(996,884,1042,934)},
{"id":"lava-pools","for":[D,R],"text":"The game map paints darker ochre patches where the ground is hollow, at G-6, I-6, G-7, H-7, H-10, J-8, I-9, J-9 and K-8. The patches are the decorator's; their floor is walked. It lies about 1.2 to 1.9 yalm under the tunnel, so I drew a ledge on the side of the tunnel and left the rest to the rock wall. Some ledges end free there on purpose. G-6 has no ledge, as its step is only about 1 yalm. Where a pool gets an edge of its own, let it follow the ledge. Middles, about: 903,757; 1172,764; 897,904; 1019,910; 1022,1287; 1269,1017; 1142,1144; 1290,1150; 1406,1014.","applies_to":b(860,735,1445,1318)},
{"id":"cracks","for":[D,R],"text":"Small hollows have no line, as on the game map: the crack in the first chamber (762,772 to 812,762), the one across the tunnel at H-6 (1068,745 to 1068,790), which is even in the walked floor, and three dark patches in the west chamber. The first crack and two of the patches are about 1.5 to 2 yalm deep in the walked floor.","applies_to":b(755,740,1080,1155)},
{"id":"door-5p0","for":[D,R],"text":"Door _5p0 stands across the whole tunnel, over the crack in the rock. The tunnel is open there from wall to wall; the box of the door is wider than the tunnel, so the check of the doors names both side walls. Door _5p4 lies far outside this map's floor (384,896; 65 yalm lower) and nothing is drawn for it.","applies_to":b(1045,730,1092,810)},
{"id":"closed-tunnel","for":[D,R],"meant":True,"text":"The tunnel piece at G-10 has solid rock at both ends and nobody gets in. It is drawn with paler lines (F-03), closed at both ends. The game map does not draw it.","applies_to":b(876,1210,966,1300)},
{"id":"exit-way","for":[D,R],"text":"The way to Yhoator Jungle ends 36 px past the zone line, as on the game map. The tunnel behind it, round to 1344,1152, is left out on purpose.","applies_to":b(1340,1100,1455,1192)},
{"id":"rock-shelves","for":[D,R],"text":"Shelves in the rock wall above the tunnels are left out on purpose: at I-7, J-7, I-8, H-8, H-9, I-10 and at the north-east and south-west corners of the west chamber. There the wall is at the foot of the rock, so the south-west corner is smaller than on the game map.","applies_to":b(750,1000,915,1175)}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Ifrit's Cauldron, map 205/1, round r0

There were no findings and no feedback.

## What I drew

- One floor of natural ground: the tunnels, the first chamber, the H-7 chamber and the west chamber, with natural walls.
- The walls follow the traced lines, with fewer points. I closed the gaps the tracer left at the bends (7 short lines of my own).
- Short ways past the exit to Yhoator Jungle and past both passages to 205/2.
- A ledge on the north and east of the pool in the H-7 chamber, a drop of about 3.4 yalm in the walked floor. The slope on the west and south-west is open.
- Ledges on the tunnel side of the pools at I-6, G-7, H-10, K-8, J-9, J-8 and I-9: the walked floor there lies about 1.2 to 1.9 yalm lower. The surveyor's note says people walk across these pools; the heights, sampled every 4 px (at I-9 taken from J-8, the same shape), show a step above the 1 yalm people can climb.
- The closed tunnel at G-10, with paler lines.

## Left out on purpose

- The base plates and strips of rock outside the tunnels, and the shelves in the rock wall.
- A line at the pool in G-6, where the step is about 1 yalm, and at the cracks and the small hollows in the first and west chambers.
- The tunnel behind the exit, beyond 36 px.
- The level 1 pieces of the brief: rock slopes, no bridges.

## Checks

- `lint` names free ends of the pools' ledges: meant.
- `doors` names _5p0, whose box is wider than the tunnel, and _5p4, which lies outside this map.
- `drops` still lists drops at the pools, the cracks and the rock slopes. I measured the walked floor at the pools; for the rock slopes I went by the pictures.

## Unsure

- The closed tunnel at G-10: F-03 has it drawn, the game map leaves it out.
- The ledges at the pools: the step is just over what people can climb, and I did not find where people get back up. If the surveyor is right that people cross freely, those seven ledges should go.
- The small hollows in the first and west chambers are 1.5 to 2 yalm deep, but the game map shows none, so they have no line.
- The pool in H-7: where exactly its slope begins is measured at some points only.
- The floor has nearly one tone, although the east lies about 16 yalm lower than the north. One step of tone is 15 yalm by default, and I did not change the heights.
''')
