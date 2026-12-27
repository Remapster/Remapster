import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The basement is all there: every way is open, the walls join, the treads and the pale tower outline follow the data and the game map. One spot misleads: at the spiral stairs the top turn runs without an edge into the floor about 15 yalms below it."
d["coverage"]["J-10"]="stepped bend with treads, walls whole"
d["new"]=[{"role":"cartographer","cell":"H-8/d2","box":[1040,1004,1080,1038],"ids":["floor-2","wall-16","wall-tb78a3"],"severity":"medium","category":"readability",
"title":"the top turn of the spiral stairs has no edge above the way in",
"text":"The top turn (floor-2) ends at y 1024, x 1043 to 1077, at -4.2 yalms. The way in from the corridor passes in front of it and under it at -19.1 to -19.3, about 15 yalms lower. No line stands between the two, so both read as one floor: a player who comes in from the corridor seems able to turn north onto the last treads, while the climb really starts in the south-east. W-05 asks for a line at a drop people cannot walk up, and F-07 gives an upper level solid edges. Your handoff stairs-top leaves the edge open as the data's end (E-01), but here floor of this same map lies below it. The brief lists no passage there, and walls.svg has a line along y 1024 in the trim stairs-top. Right would be one ledge along the end of floor-2, from the end of wall-tb78a3 at (1043, 1024) to the end of wall-16 at (1077, 1024). The way in below it, y 1024 to 1037, stays open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 184/15

One finding, medium, for the cartographer: at H-8 the top turn of the spiral stairs ends about 15 yalms above the way in, with no line. All 36 cells were looked at.

## Unsure

- **The ledge at H-8.** E-01 leaves the wall open where the floor ends at the data's edge; W-05 and F-07 ask for a line at such a drop. I put the drop first, because floor of the same map lies below. The end looks like the way up to 184/1, though the brief lists no passage there. If the editors know it as one, another way to set the two floors apart may be better than a line.
- **Laid or natural floor.** The whole map is drawn as natural ground with uneven walls. In the 3D view the walls are rough rock, which fits. The floor has inlaid stone patterns in the round hall (G-9), in the middle of the spiral stairs (H-8) and along some corridors, so parts of it could count as laid (F-01). I raised nothing.
- **The west corridor and its branch (E-7 to I-7, G-6, H-6).** The game map does not show them. The data has them as floor joined to the rest, and they are drawn. The corridor stops open at x 576; the zone's geometry has nothing beyond it.
- **"Basement".** The label stands where the game map prints it. The title banner here says "Map #4", not "Basement", so the label is still needed.

## What the checks flag and why it is fine

- Door _543 "wall through": its box is wider than the corridor and stands in the rock on both sides; the corridor is open.
- Loose ends at (576, 881) and (576, 911): the open west end. Those at H-8 belong to the finding or to the foot of the stairs.
- Six stubs: the short walls beside the three cell doors.
- Drops with no line: short pieces, 2.3 yalms at most, listed at the bends and wall edges; by position they fit the foot of the leaning rock wall, as the cartographer's handoff says. I did not look at each one in 3D.
""")
