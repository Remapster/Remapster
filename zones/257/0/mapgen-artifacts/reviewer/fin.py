import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The town reads well: every walked street, court and hall is drawn where the data has it, all three exits are open, and the names and buildings of the game map are there. Three things mislead: the arrow to Rala Waterways lies on the open street, the square tower hides a terrace people walk on, and the road to the castle breaks off and goes on as two bare lines. The rest is small."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d["new"]=[
f("decorator","F-7/c3",[698,886,846,912],["exit.zone_line:z754"],"medium","readability","The arrow to Rala Waterways lies on the open street",
 "The arrow runs from x 774 to 834 at y 898, on street people walk, 30 px past the end of the dashed sides (x 744) and in the tone of the street. It reads as 'go east along the street', but the way starts at the quay, in the parapet's opening at x 710, and runs under the street. Right: the arrow belongs to the dashed way, for example between the two dashed lines from about x 712 to 744, with the leader's dot ending before it at the mouth. The label itself stands well. Also in: G-7."),
f("decorator","I-8/a3",[1067,1017,1149,1088],["tower-square","tower-square-dome"],"medium","missing","The square tower hides the ramp's terrace",
 "The paper fill of tower-square covers the round bay of floor-9 (x 1109 to 1149, y 1037 to 1067) and its dashed edge wall-tdffd9. walkable.geojson has the bay as walked floor, reached from the ramp at height 11.5, and the 3D view from (1185,1030) shows it open under the tower's arch. The style guide keeps what the game map draws only as long as it hides no floor people walk on, and lets what lies below a bridge run on with dashed walls. Right: tower and dome stay whole as outlines, but the bay's floor and its dashed edge show inside them, and the bay is seen to open to the ramp at x 1149. If the aqueduct's own walls then run through the tower, keep the fill only where there is no bay."),
f("cartographer","L-6/c4",[1530,620,1886,1077],["floor-10","floor-11","castle-road"],"medium","missing","The road to the castle has no floor past y 812",
 "floor-10 stops at y 812 in a hard cut from near white to paper. floor-11 beyond it is so faint that it does not show, and from y 690 the road is only the two thin lines of castle-road, which read as a stray outline, not as a road. The texture map shows the paved road running on without a break from y 812 to y 668 and again at (1760 to 1811, 860 to 988), and the game map draws it as a road of the same kind all the way to its open end by the castle's name. Right: one road floor along the whole course, in floor or context, that fades only at its far end near x 1886, with no cut at y 812. The course of castle-road is good and can be followed; once the floor has its own sides, the decorator's lines on top are no longer needed. Also in: L-5, M-5, N-5 to N-8."),
f("cartographer","I-4/b2",[1137,478,1188,508],["wall-t2baf0","wall-tcba1c"],"low","correctness","The aqueducts' outer walls cut into the two round domes",
 "At the north bend wall-t2baf0 runs through the edge of tower-north-dome between (1144,504) and (1184,483), so the two lines merge into a blot. The texture map has the aqueduct's outer edge here on the tower's base, from about (1141,496) to (1183,474), 6 to 9 px further out, and the game map leaves clear floor between the dome and the wall. Right: move the wall's points at the bend out to that edge, with floor-12 along. The same at the north-east bend: wall-tcba1c and floor-13 at tower-north-east-dome, from (1506,535) to (1544,510). Also in: L-4."),
f("cartographer","M-4/c3",[1600,492,1700,1640],["floor-12","floor-13","wall-t2baf0","wall-tcba1c"],"low","design","The aqueducts' open ends are cut off bare",
 "floor-13 ends at x 1677 (y 492 to 561) and floor-12 at x 1616 (y 1562 to 1630) in a straight edge of tone with no line, as if the drawing were cut. The game map lets both run on and fade out, the northern one to about x 1785. Right: a piece in context past each end, so that compose fades it; the northern one as far as the game map draws it. Also in: M-12, M-13."),
f("cartographer","F-10/d1",[794,1230,846,1290],["wall-t60be6"],"low","correctness","The library's outline is doubled in the north-east",
 "wall-t60be6 follows the library as a run of short straight pieces, up to 2 px outside the circle the decorator draws, so the outline is thicker and uneven from (794,1234) to (843,1285). Right: the wall lies on the circle with centre (784,1293) and radius 59. Also in: G-10."),
f("compose","J-7/b2",[1141,872,1274,1116],["floor-9","floor-10","floor-12","floor-13"],"low","design","Tones on the ramp and the aqueducts do not follow the height",
 "Three spots. The shop's portico (1248 to 1274, 872 to 926) is a step lighter than the ramp beside it, though it is only 0.6 yalm higher (22.7 against 22.1): the edge of a step falls between them. On the ramp the steps have slanted and notched edges, as at (1158 to 1195, 1038) and (1197 to 1248, 1048), where a straight line across the lane is wanted. The aqueducts, at 25 yalm and more, have the plain tone of the street at 0, darker than the ramp and the esplanade they stand above. Also in: I-7, I-8, L-7."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of Eastern Adoulin, 257/0

Seven findings: three medium (two for named roles' labels and landmarks, one for the castle road), four low, one of them for compose.

## Checked and left as it is

- All floor of `walkable.geojson` is inside the drawn floor, apart from slivers under 8 square yalms and the strip past the bridge's exit.
- `reach` lists three islands. They come from the aqueduct's solid edges, which lie over the street as a bridge does; people walk through below. The part east of the gate at x 1445 is closed in the game as well.
- `lint`: the gap at (710,906) is the waterway's mouth. The loose ends are open ends of the aqueducts, the two shore lines, the ramp's divider and the lines beside its two stairs.
- `drops` beside walked floor: lamps, planters, carts and furniture.
- `leaders`: cafe, library and auction house have no room in the data, so their leaders end on the building. The cafe's leader crosses more lines than the proposed rule allows, but follows the game map's own.
- The house blocks stay paper: filled, the streets would no longer read.
- N-13 holds only the game map's compass.

## Unsure

- The castle road: how much of it belongs on the map. Nobody reaches it, and its outer edge at y 620 is an estimate of the decorator's.
- The square tower: the game map draws it whole, and the terrace lies under it. The finding asks for both to show; an editor may prefer the tower alone.
- The tones: whether bridges nobody reaches should take the tone of their height is not settled in the style guide.
""")
