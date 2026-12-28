import json
new=[
dict(map="274/2",role="cartographer",cell="F-4",box=[704,446,888,632],ids=["floor-%d"%i for i in range(13,26)],severity="low",category="correctness",
 title="Corridors and octagonal chambers are drawn out to the slab behind their walls, wider than on 274/1",
 text="This takes the place of F004, which asked the wrong map. Both maps use the same corridor and chamber pieces at the same scale, but 274/2 draws corridors 18 px wide and chambers 54 px across, 274/1 14 px and about 46 to 48 px (Z-01). The walls in the data stand where 274/1 draws them: here the traced walls of the corridor at x 760 to 832 lie at y 470 and 482, while the map has them at y 467 and 485, and the walkable floor ends at the traced ones too. The chamber at (732, 476) is traced from x 709 and y 453, and drawn from x 705 and y 449. What lies outside is floor slab behind the walls, where nobody walks (M-03). Right is as on 274/1: corridors 14 px wide on the same middle line, chambers in to their traced walls, doorways still at their true width of 12 px. The same goes for the corridors and chambers of every floor named here; the outlines of the halls stay."),
dict(map="274/1",role="data",cell="N-7",box=[1786,850,1840,878],ids=["floor-99"],severity="medium",category="missing",
 title="The way out at the east gate has no exit label",
 text="The way at the east gate is drawn open and fades out like an exit, but has no name and no arrow, and exits.json is empty on both maps. The cartographer of this map says, in the reply to F002, that features.geojson has a marker 'zone' at this gate that leads to zone 267. I cannot see that file, so please check it. If it holds, the exit is missing from the list the labels are made from, and a player finds no way out of the zone named on either map. Right is an exit label with the name of zone 267 from the data and its arrow, east of the gate (E-04, E-05). If it is no exit, the way should end at a wall (E-01)."),
]
ch=[
dict(id="F001",status="fixed",why="All four square halls (F-6, I-4, K-7, H-9) now have a notch in the middle of each side, in floor and wall, of the same size as in the square halls of 274/2. The openings are open."),
dict(id="F002",status="accepted",why="The outlines are still holes, and that is fine. By the cartographer's reply, confirmed by the map's reviewer, a marker at each opening leads to this zone, so people go on from there. I judged only by the floor straight below, which does not show where the game moves people. I cannot see the markers myself."),
dict(id="F003",status="fixed",why="Four labels stand on the paper, one beside the way to each platform, as on 274/1. They are clear of the walls and of the horizontal grid lines."),
dict(id="F004",status="withdrawn",why="I was wrong about which map to change. The traced walls on both maps stand about 12 px apart, inside the slab I measured, so 274/1 is right. The difference is still there; it is now a new low finding on 274/2, which carries its points."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The square halls and the lift's labels now match on both maps. What still differs is the width of the corridors and chambers, where 274/2 is the one that is too wide. The east gate of 274/1 seems to be an exit whose name is missing from the data.","new":new,"changes":ch},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, 274 (Outer Ra'Kaznar)

The square halls of 274/1 and the lift labels of 274/2 are fixed, and now match the other map. The six holes of 274/1 stay holes. Two new findings: one low for the cartographer of 274/2, one medium for `data`.

## Corrected from r0

- **Corridor widths (F004).** I asked 274/1 to widen its corridors. That was wrong: I had measured the floor slab, not the walls. The traced walls on both maps fit 274/1. I withdrew F004 and raised it on 274/2, as low. It is a blemish and misleads nobody.
- **Holes (F002).** I took them for pits because no floor lies below. By the replies, markers in the data lead from them to this zone.

## Unsure

- **Where the six holes land.** Neither the replies nor my files say.
- **East gate of 274/1 (N-7).** That it leads to zone 267 comes from the cartographer's reply; `features.geojson` is not in my sandbox. `exits.json` is empty, so I raised it for `data`.
- **The lift as the passage.** `passages.json` is empty. That the lift joins the maps is my reading of the two matching shafts.
- **West chambers.** 274/1 (C-7) and 274/2 (C-8) are drawn differently, but so are their textures. They may be warps.
""")
