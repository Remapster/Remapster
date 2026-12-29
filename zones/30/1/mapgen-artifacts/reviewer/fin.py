import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map follows the game map well: every island, both valleys, the hills, the pit and the tunnel are there, and the lines are calm. The north valley is wrong in two places: a way is drawn between its two halves where there is none, and its south-west side has floor over open air. The exits need a decision by the editors, as the map names none."
C="cartographer"
d["new"]=[
{"role":C,"cell":"G-7/c1","box":[896,826,922,862],"ids":["floor-3","wall-4","wall-5"],"severity":"high","category":"wrong",
"title":"floor-3 joins the two halves of the north valley where no way is",
"text":"The map draws a way about 12 px wide from (914, 836) to (902, 852), between wall-4 and wall-5. The data has no level ground there: the upper floor ends at (914, 841) and the lower one starts at (905, 857). Between them lie the cliff, down to -13 yalms, and the foot of the hill, a step of 0.1 to 3.8 yalms at (916, 840). The walkable data does run on over that slope, as it does over every hill's foot here. The game map too closes the spot with one line from about (920, 843) to (907, 857). It is the same case as wall-9 and wall-10, which are drawn right. Split floor-3 in two. Let the upper floor's cliff run from about (917, 822) by (914, 829) and (913, 838) to meet wall-5 at (914, 841), let the lower floor's cliff come from (890, 851) to meet the hill's foot at (905, 857), and join the two points with one cliff line, as wall-10 does. Name the new piece in the handoff islands-apart, as reach will list it."},
{"role":C,"cell":"G-7/b3","box":[850,904,886,930],"ids":["floor-3","wall-4"],"severity":"medium","category":"correctness",
"title":"The north valley's south-west side has floor over open air",
"text":"Between (855, 908) and (882, 927) floor-3 covers a gap with loose rocks, up to 17 px south of the real edge. In the texture, the height map and the walkable floor the edge runs from (850, 902) by (853, 907), (861, 910), (874, 907) and (880, 910), then south along x 881 to (882, 934). The game map has the same step, at about y 910. wall-4 goes on to (858, 917) and (860, 927) instead and only turns back there. Bring wall-4 and floor-3 to the real edge."},
{"role":C,"cell":"J-9/d2","box":[1318,1096,1368,1144],"ids":["wall-2","floor-1"],"severity":"low","category":"correctness",
"title":"The pit's south-west corner is cut off",
"text":"wall-2 runs slantwise from (1327, 1123) to (1340, 1138), but the ground is gone as far as (1322, 1132), (1328, 1139) and (1334, 1141) there, so floor is drawn up to about 8 px over the drop. The height map and the game map both show a nearly even ring with four corners. Take the corner out to about (1326, 1134) and (1333, 1140), and the south-east one to about (1362, 1134). The floor goes over the edge in the same way, by 5 to 10 px, at the bay's corner (1300, 1203), wall-1."},
{"role":C,"cell":"G-7/d4","box":[952,930,980,1018],"ids":["wall-17","wall-18","wall-19"],"severity":"low","category":"design",
"title":"The hills' upper edges stop blunt beside the tunnel",
"text":"wall-17 at (967, 936), both ends of wall-19 at (964, 955) and (964, 997), and wall-18 at about (973, 1012) end in the open with a round, full-width end. W-10 asks for a taper or a join. The game map lets these lines run together in a point at the end of each gully. They end within 6 px of the foot's line, so compose takes them as joined and does not taper them. End each on the line beside it, wall-5, wall-4 or wall-3, close to the tunnel mouth, without closing the mouth. Also in: H-7, G-8, H-8."},
{"role":"data","cell":"E-7/b4","box":[630,934,642,946],"ids":[],"severity":"medium","category":"missing",
"title":"Two zone markers, but no exit and no label",
"text":"features.geojson has two zone markers placed by hand: zone 31 at (636, 940) and zone 25 at (1764, 1105). exits.json is empty, so the map shows no way out. Both stand off the drawn floor. The first is over loose rocks and the second over nothing, and the game map prints nothing at either. Please decide whether they are exits of this map and where they belong. If so, exits.json needs them with their names, and the decorator can place the labels. Also in: N-9."},
]
c=d["coverage"]
c["G-7"]="floor-3 draws a way at (908, 845) that is not there, and floor over a gap at (868, 918), see the findings; tunnel mouth open, wall-9 right"
c["J-9"]="bay and coast fine; the pit's south-west corner is cut off, see the finding"
c["H-7"]="tunnel top and the northern heights' lines, ends taper; wall-17 stops blunt beside the tunnel, see the finding"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 30/1

All 41 cells looked at. Two faults must be put right, both in the north valley (G-7): a way that does not exist, and floor over open air. Two more are small.

## Unsure

- **Exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. This is for the editors.
- **Small islands.** The data has no walkable floor on them, and they are drawn with full lines. If players cannot get there, F-03 asks for paler lines. The game map fills them like the big island, so I left them.
- **West islet** (islet-west). It is only on the game map, which fills it as land. Here it has a pale outline and no floor (S-02, F-04). I let it stand.
- **North-east scrap** at (1508, 868), about 175 square yalms of walkable floor at the data's edge, is left out. Nothing leads to it, so I raised nothing.

## The tools' lists

- **lint**: 13 loose ends. Eleven are open ends in the north, where the data stops, and are right. Two are blunt ends in the finding, which has two more that lint does not list.
- **reach**: 20 islands, all meant. I measured the joins of the valleys and the shelves: steps of 3 yalms and more, or cliffs. The missing split in the north valley is not in its list.
- **drops**: 177 beside walked floor. The tallest sit at the island's rim, where the line is a few px off a ragged cliff. The larger misses are in the findings.
- **doors, labels, leaders**: the map has none.
""")
