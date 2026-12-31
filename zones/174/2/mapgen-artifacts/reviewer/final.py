import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="Eleven rocks that stand free on the sand now have a closed outline with paper inside (W-08), and the ten rock shoulders of the feedback are drawn point by point. Every way, exit and passage is open. One rock is still missing: the block in the low cave at K-8 is drawn as floor."
d["remarks"]={"cartographer:more-rock-shoulders":"followed"}
d["new"]=[{"role":"cartographer","cell":"K-8/b2","box":[1384,982,1406,1006],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"The free-standing rock in the low cave has no outline",
"text":"The map shows plain floor at (1394, 995), where a block of rock about 14 px wide and 18 px high on the map stands free on the sand. W-08 on the dungeon page wants a closed outline with bare paper inside from about 10 px across, also where the game map leaves the rock out. The handoff small-rocks-left-out calls it a doubtful mound; I looked, and it is a rock. In 3D, from (1424, 1000) and (1376, 1020), it is a block with steep sides and a flat top. Its top lies at -7.7 to -8.1 yalm. South of it the sand is at -10.6 to -11.2, a face of about 3 yalm. To the east it falls 1.5 yalm to a skirt of rock and again to the sand at -11.4. On its lowest side, the west, it rises from -9.3 to -7.9 within 4 px (1.25 yalm), about 50 degrees, so it is no low mound that people walk over (climb in the brief: under 50 degrees). People walk round it: about 15 px stay free to the cave's west wall. Right: one closed natural wall line round the block, by about (1390, 986), (1397, 986), (1402, 991), (1402, 997), (1397, 1004), (1390, 1004), (1387, 999) and (1388, 990), and the floor taken out inside, as at wall-1 to wall-11. The wide skirt of rock round its foot stays floor. It is no hole and gets no mark."}]
d["changes"]=[]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Report of the reviewer, 174/2, review r0 (ticket for W-08)

All 58 cells looked at. One new finding, medium, for the cartographer: the rock in the low cave at K-8, near (1394, 995), has no outline.

- **W-08:** the map has it for eleven rocks, wall-1 to wall-11, each closed, with paper inside and floor all round. A search of the height map for other free rocks found only the one at K-8.
- **more-rock-shoulders:** followed. All ten shoulders have every point of the remark, in the wall and in the floor's edge.

## Routes

- Cape Teriggan (G-2) to the fork at H-4, by G-3 and H-3: clear.
- H-4 by H-5, G-6 and F-6 to the west passage to 174/16 (F-7): clear, past three outlined rocks.
- F-7 by F-8, E-9, F-11 and F-12 to the west passage to 174/1 (F-13): clear.
- F-12 by G-12 and H-12 to the east passage to 174/1 (H-13): clear.
- H-12 by H-11, I-11 and J-11 to the east cave (K-11): clear, a dead end closed by its wall.
- I-11 by I-10, I-9 and H-9 to the middle passage to 174/15 (G-9, G-10): clear; the narrow doorway reads as open.
- G-9 by G-8 to F-7: clear.
- I-9 by I-8, I-7 and I-6 to H-4, with the loop round the pillar at J-6 and J-7: clear.
- I-5 by J-5, K-6, K-7 and L-7 to the low cave (K-8), and on to its passage to 174/16 (K-9, J-9): clear; the rock at K-8 is not shown (new finding).
- K-8 by L-8 and M-8 to the end cave (M-9): clear, a dead end closed by its wall.

## What I am unsure of

- **Rock shelves along the walls (W-05).** The height map has shelves with no line. At nine ramps one runs about 26 to 36 px along the wall opposite the shoulder, 1.7 to 2.9 yalm high; an example is (1037, 598) to (1035, 624). Their width is mostly 10 to 13 px, up to about 20 px at the upper end, where the drop is lower. In the low cave there are two, near (1385, 1010) and (1445, 1002), about 11 to 15 px wide and up to 2 yalm high. W-05 leaves out a shelf up to about 2 yalm high and no more than 10 px wide, so these are at or just over its limits. The game map draws none, no way depends on them, and the remark on these ramps does not name them. I raised nothing; an editor may want to decide it for all of them alike.
- **The rock in the doorway of _4u0**, at (903, 1170): the cartographer says it is about 11 px across and stands free. An outline would shut the doorway, so I agree that it stays out.
- **The low stones** at (1004, 403), (1132, 531), (1260, 876) and (1397, 1075): by the heights people can step or walk onto them from at least one side, so I agree that they have no outline.

## The tools

- lint, reach, doors, labels and leaders found nothing.
- drops lists 35 short steps with no line, the tallest 1.8 yalm and the longest 3.3 yalm long (handoff small-rock-steps). I looked at them in the cell pictures and the heights and raised none.
""")
