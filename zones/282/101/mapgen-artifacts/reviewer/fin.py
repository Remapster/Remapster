import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads well: its rim is closed all round and lies on the foot of the cliffs, also in the north, where the cliff belongs to map 282/0. The rocks are closed, the island has its bank and shore. One fault: two rocks south of the island are open hooks instead of rocks."
d['remarks']={"decorator:wood-round-the-arena":"followed: there is no wood. Views from the island to the north, east, south and west, with the geometry of the whole zone, show bare rock and snow all round, so by its own condition nothing is drawn."}
d['new']=[{"role":"cartographer","cell":"H-9/c1","box":[1010,1070,1064,1193],"ids":["ledge-2","ledge-3"],"severity":"medium","category":"readability",
"title":"ledge-2 and ledge-3 are open hooks, not rocks",
"text":"South of the island two short bent strokes stand on open floor, at (1045,1093) and (1030,1168). They read as torn pieces of a cliff; nobody can tell that they are rocks. Also in: H-8. Each is a single rock about 2 to 2.6 yalm high, of the same kind as those round it. Your handoff rocks-by-island leaves them open because one flank can be walked up. But wall-7 and wall-t9a67a have such a flank too (wall-7 rises about 2.7 yalm over 45 px from the east) and are closed, so that all these rocks look the same, as your handoff closed-rocks says. One kind of thing needs one look (Z-01, F-05). Right: a closed outline with paper inside and no floor for both, like wall-6 beside the island. The foot of the first runs about (1029,1092) (1031,1076) (1038,1072) (1062,1094) (1043,1114) (1032,1106); of the second about (1012,1152) (1049,1142) (1055,1157) (1051,1168) (1030,1191) (1020,1191). Take the exact foot from the arena height map, and keep the gap to the stencil rock-south at (1076,1108)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 282/101

## Routes

The map has no exit, passage or named place, so the walk starts on the lake, its largest floor.

- Round the lake along the rim (D-8, D-6, E-5, H-5, K-5, L-8, L-10, K-11, I-11, F-12, E-10, D-9): closed all round, no false opening. The north rim (F-4 to J-5) matches the foot of the cliff in the view of the whole zone.
- Between the rim and the west rock (D-9, E-9): narrow but open; the height map has lake floor there.
- Between the two north-west rocks (F-5, G-6): about 1 yalm wide and open in the height map. The north-east rocks (J-6) touch, so one outline is right.
- From the lake onto the island (H-7, I-8, H-8): up across the pale shore in the north and east; the dark bank in the west and south-west is steep in the height map.
- South of the island (H-8, H-9): two open hooks that nobody can read as rocks. Raised.

## Checks

- lint, reach, doors, labels, leaders and decor-check: nothing to raise. The two islands of reach are meant: the arena has no exit, and the shore line is walked across.
- drops: the lines it lists are the straight ends of the data, steps higher up the cliffs, or tops of closed rocks.
- Large ground out of reach: the high rocks are closed, with no floor inside.
- decorator:wood-round-the-arena: no wood in the views to the four sides.

## Unsure

- The lake is drawn as floor. In the pictures it looks like water: the feet of the rocks and the island are green up to a sharp line at about -0.1 yalm. But the data marks no water, and people walk on this floor. An editor who knows the place should say whether it gets the lake colour. Not raised, as the handoffs lake-or-floor and lake-not-filled ask it already.
- Whether people can really get up the two rocks south of the island was not tried in the game.
""")
