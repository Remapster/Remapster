import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"E-10":"cleft at (647, 1278) joins without a gap; scenery hall","E-11":"south-east corner joins wall-2; scenery hall"})
d['summary']="The map shows the wrong side of the exit. Drawn is a hall behind a shut gate that nobody walks; the corridor and the round chamber where people arrive are missing, and the arrow to Fei'Yin points into them. The lines themselves are clean, but the drawing has to move to the other side of the zone line."
ev=("How one can tell, all in features.geojson and the 3D view: people arrive from Fei'Yin in the box z5q1 (role arrival) at (890, 1028), which is EAST of the zone line z5q0 at x 829. "
"The zone line's direction is west (dir -1, 0; angle 180), so people leave by walking west into it. "
"The gate at x 730 to 746 is shut and stands west of the zone line, so nobody gets as far as the gate, let alone the hall behind it. The hall has no arrival, no exit and no other way in, and its ground just stops at both ends. "
"From (890, 1028), yaw 90, the 3D view shows the corridor open all the way to the chamber.")
d['new']=[
{"role":"cartographer","cell":"F-8","box":[384,612,1660,1444],
 "ids":["floor-1","floor-2","wall-t5f44d","wall-t77fed","wall-te3523","wall-t09b21","wall-tdbc13","wall-1","wall-2"],
 "severity":"critical","category":"wrong","title":"The hall behind the exit is drawn; the corridor and round chamber people walk in are missing",
 "text":"The map is drawn on the wrong side of exit z5q0. "+ev+" What right looks like: the map's floor (floor-L0) is the corridor from the zone line at x 829 east to about x 1280 and the round chamber from there to about x 1652, y 833 to 1223, with full lines. "
 "The traced lines are in walls.svg: the corridor's foot is wall-t0d03f and wall-t9f1b3 (y 981 and 1075, with ribs to y 992 and 1064 near x 834 to 865, 1000 to 1032 and 1208 to 1240, which W-07 may let go); the chamber's rim is wall-t77630, wall-tf2fd4, wall-t36ce1 and wall-t97cd0; three rock pillars stand against it, wall-ta2b37, wall-t0d770 and wall-t5338e. The rim lines are traced along the back of a sloping base, and the floor's edge lies about 12 to 18 px further in, so choose one line and join corridor, rim and pillars without a gap. "
 "The round platform in the middle, (1346, 917) to (1568, 1139), is about 0.35 yalm high, with two low steps on its west side: plain floor without a ledge (W-05). "
 "West of the zone line only a short way past the exit goes in context, from x 829 to about x 750 in front of the gate (E-02). The hall, floor-1 with the seven walls listed here, goes: it is the room behind an exit, which is never drawn (E-02). "
 "The surveyor's handoff beyond-gate and the brief's words on floor past the exit say the opposite; they rest on the same mistake, as does reachable.geojson, so svgq.py reach may complain about the right drawing. Say so in the handoff. Also in: C-5 to E-11, G-8 to M-9."},
{"role":"decorator","cell":"F-8/d3","box":[829,1000,1067,1060],"ids":["exit.zone_line:z5q0","gate-step"],
 "severity":"high","category":"wrong","title":"The arrow to Fei'Yin points into the arena instead of out of it",
 "text":"People arrive at (890, 1028), east of the zone line at x 829, and leave by walking west. The arrow with angle 0 and the name at x 941 to 1067 stand on the corridor people walk in and send them the wrong way. The data's angle 180 was right: point the arrow west, from the end of the short way past the exit (about x 745), with the name to the left of its tip, on the paper where the hall is drawn now. Fit it to the cartographer's new drawing. "
 "gate-step belongs to the hall behind the gate and goes with it."},
{"role":"surveyor","cell":"F-8","box":[748,820,1660,1228],"ids":[],
 "severity":"medium","category":"wrong","title":"The handoff beyond-gate calls the arena's own floor ground past the exit",
 "text":"The handoff says that the corridor and round chamber lie past exit z5q0 and that nobody walks there. It is the other way round: people arrive at z5q1, (890, 1028), east of the zone line, and leave west; the hall west of the shut gate is what nobody walks. Correct beyond-gate, and the handoffs gate-east, open-ends, rock-front-east and removed as far as they treat the hall as the map. The trim already shows corridor and chamber whole, so its cuts need no change for this; look only whether its target, name and why still fit, and whether the chamber's floor counts in the cover."},
{"role":"data","cell":"F-8","box":[808,924,901,1132],"ids":[],
 "severity":"critical","category":"wrong","title":"The reach data starts on the wrong side of zone line z5q0",
 "text":"walkable.geojson and reachable.geojson hold only the hall west of the gate, (387, 612) to (725, 1444), and the brief lists the corridor and chamber as floor past the exit. The arrival box z5q1 at (890, 1028) lies east of the zone line at x 829, and the line's direction is west, so the walked side is the east. The side should be taken from the arrival box. Until then the brief, svgq.py reach and the drops judge this map by the wrong floor."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 206/0, Qu'Bia Arena

The map shows the wrong side of the exit. The hall it draws lies behind a shut gate, and nobody walks there. The corridor and round chamber where people arrive are missing.

## Routes

- From the arrival at (890, 1028) east to the round chamber, F-8 to M-8: not on the map. Raised for the cartographer; the 3D view shows the way open.
- From the arrival west to Fei'Yin, G-8 to F-8: the arrow points the other way. Raised for the decorator.
- From the north end of the hall to the gate, D-5 to F-8: reads well and has no gap, but nobody walks there. Part of the cartographer's finding.
- From the south end of the hall to the gate, D-11 to F-8: the same.

## Checks

`svgq.py finish`, `labels`, `leaders` and `decor-check` are clear. They judge by the same floor data as the drawing, so they cannot see this fault. The three drops `measure.py` lists elsewhere are the rock pillars of the missing chamber.

## Unsure

- There is no game map, and nobody tried this in the game. That the east side is the walked one rests on the arrival box, the direction of the zone line and the shut gate, which all agree.
- The floor data has nothing for corridor and chamber, so whether unseen walls stand there is not known.
- Whether the wall line of the chamber should follow the foot or the back of its sloping base is left to the cartographer.
- `reach` and the brief may go on contradicting a right drawing until the data is put right.
""")
