import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="A clear, simple map that matches the game map: four halls, the ring of corridors, eight cells, the middle chamber and the stepped way up to 177/1 are all there, closed where they should be and open at every door. Two blemishes only: the middle chamber is about 2.5 yalm too wide on its east and west side, and small dark spots show where two wall paths meet in a straight wall."
d['coverage'].update({
"H-8":"middle chamber at its place and closed, south neck open; its east and west walls stand about 2.5 yalm outside the floor",
"H-9":"neck, corridor and both cells right; door _4xx fills a neck that is open at its true width, so 'no line' is fine; thick spots at (978,1137), (1070,1137), (1024,1166)",
"I-9":"south-east hall whole and closed, necks open",
"J-9":"only the east tip of the south-east hall, closed and joined"})
d['new']=[
{"role":"cartographer","cell":"H-8/b4","box":[992,1032,1056,1076],"ids":["wall-11","floor-1"],"severity":"low","category":"correctness",
"title":"The middle chamber is too wide on its east and west side",
"text":"wall-11 runs at x 994 and x 1054, but the flat floor at -16 yalm ends at about x 1002 and x 1046: along y 1056 the height map jumps there from -16.0 to -11.9 yalm. The strips outside are the wall mouldings that the brief lists under 'Not floor'; walkable.geojson counts them, but the 3D view shows a wall there. Right: move only these two sides of wall-11, and the edge of floor-1 with them, to about x 1002 and x 1046, and let them join the slanted sides north and south. The north end and the neck stay as they are."},
{"role":"cartographer","cell":"H-7/c3","box":[974,877,1074,914],"ids":["wall-1","wall-2","wall-3","wall-4","wall-5","wall-6","wall-7","wall-8","wall-9","wall-10","wall-11"],"severity":"low","category":"readability",
"title":"Small dark spots where two wall paths meet in a straight wall",
"text":"At normal size a short darker, thicker spot shows in the middle of a straight wall wherever one path ends on the next: (978,881), (1070,881), (1024,910), (882,1024), (910,1024), (1138,1024), (1166,1024), (978,1137), (1070,1137), (1024,1166). Close up the line has its right width; the two ends are drawn over each other. Right: the same walls at the same places, but with each of these joints moved to the nearest corner of the wall, where it does not show. Also in: G-8, I-8, H-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 177/8

No finding above low.

What I am unsure of:

- **Middle chamber (H-8).** Measured, its sides are about 2.5 yalm too far out each. The game map draws it wide too, and walkable.geojson counts the strips, so I raised it as low.
- **Passage to 177/1 (G-7).** The way past it is 14 px long, not the 32 px of E-02. I took the cartographer's reason: a longer piece would lie on the north-west hall. It is faint and has no side walls.
- **Tone of the ramp (G-6, H-6).** It climbs 16 yalm and stays in one tone. One step of tone is 15 yalm here, so this follows from compose's settings, and the stair lines show the climb. No finding, but an editor may want it otherwise (H-02).
- **Stair lines.** They close up to about 2 px at the inner corners of the bends. The middle of the way keeps 5 px, so I left it.
- **Cells.** They lie behind doors, but the data keeps none of them apart as a room, so floor with walls is right (R-02).
""")
