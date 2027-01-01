import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"G-11":"Both tunnels and the south-west chamber fit the texture; hole filled up to its line, no arrow, as it should be.",
"H-11":"Mirror of G-11: ways open, hole filled, walls joined.",
"G-12":"South end of the chamber closed all round, as on the game map.",
"H-12":"South end of the chamber closed all round; the nook in its east wall is in the data."})
d['summary']="The ticket's changes are all in the map: the middle pool has a rounded, uneven shore, the southern passage fades out straight without a hook, and the rock column beside the pool has its outline. All ways, the exit and the five passages are open and agree with the data and the game map. What is left is one low finding: two free rocks in the ring tunnel have no outline."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[{"role":"cartographer","cell":"H-4/d3","box":[1055,517,1065,529],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"Two free rocks in the ring tunnel have no outline",
"text":"At (1060, 523) a rock of about 8 by 11 px stands free in the east side of the ring tunnel, with floor all round it. The height map has its foot rising steeply from -0.4 to over 1 yalm and its tip at about 4.8 yalm, so people walk round it. A second one of the same shape and height, about 11 by 8 px, stands at (1012, 612) in the south side, box 1007,608 to 1019,617. Both cover about 72 square px, nearly as much as the pillar wall-1 in G-7 (about 78), which has its outline. They are at the lower limit of W-08 (from about 10 px across, also where the game map leaves it out). Right: each has a small closed natural outline along its foot, with bare paper inside, like wall-1 and wall-3. The smaller stalagmites beside them stay out. Also in: H-5."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"The north-west corner runs in a curve from about (939,893) to (953,878) and the south side is an uneven bow; size and place are the same, and water and shore follow the new cut without a gap."},
{"id":"F002","status":"fixed","why":"The decorator made the arrow half its size. Its light border keeps clear of both tunnel walls, which have full strength; only the ledge fades where the arrow crosses it, as E-09 wants."},
{"id":"F003","status":"fixed","why":"Both sides of floor-8 run straight on to the south-east and fade out about level; nothing turns in along the open end."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of map 193/1, Ordelle's Caves (ticket of 2026-12-31)

All 29 cells looked at. The ticket's changes are all there: the rounded middle pool with its new water and shore (F001), the straight ends of the southern passage (F003) and the outline of the rock column at (919, 927). F002 is fixed too, by a smaller arrow. One new finding, low: two free rocks in the ring tunnel without an outline.
The checks for reach, lint, doors, labels, leaders and decor find nothing. The drops check lists 12 spots of at most 1.4 yalm, each 3.6 yalm long or less; I did not look at them one by one and saw no missing ledge in the pictures.

## Routes

- La Theine Plateau to the passage at (928, 512): H-2, G-2, G-3, F-3, F-4, G-4, G-5, H-5, H-4, G-4. Clear all the way.
- La Theine Plateau to the passage at (1184, 704): H-2, G-2, G-3, H-3, I-3, I-4, I-5, I-6. The pond fills the tunnel's mouth in H-3; people wade through, and the thin shore does not look like a wall.
- Passage at (960, 800) to the south ledge: H-6, G-6, G-7, G-8. The ledge and its arrow show that nobody gets up from the north.
- Passage at (864, 1088) to the middle chamber: G-9, G-8, G-7. Down the ledge, one way, as the arrow shows.
- Passage at (1056, 1152) to the four south chambers: H-9, H-10, H-11, G-11, G-10, G-12, H-12. The chambers are dead ends with a hole each.

## Unsure

- **Free rocks**: the two in the finding are 8 by 11 px, right at the limit of W-08. A smaller one at (906, 909), about 10 by 7 px and 46 square px, I left out. An editor may draw the limit elsewhere.
- **Stair lines** (`stepped-slopes`): the cartographer calls the bends near the passages a natural slope, the decorator draws eight flights. The texture shows lines across the climb, so I let them stand by F-08. The game map has none.
- **Exit arrow**: it starts about 25 px beside the end of the drawn way. The game map has a similar gap, so I raised nothing.
- **Tone**: the floor falls to about -32 yalm in the south tunnel and the tone changes only a little. No heights are set on this map, so I raised nothing.
- **Holes**: that cave floor lies below all four I take from the handoffs; the last run looked down only the north-west one.
''')
