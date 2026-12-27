import json
b=lambda *a:{"box":list(a)}
C,R,D="cartographer","reviewer","decorator"
h=[
("se-chamber",[C,D,R],"The south-east chamber is not on the game map. The data has it on this map: one turn of stairs that comes from 158/1 at 160 on the west side of its north edge, climbs by west, south and east to 172, and leaves to 158/3 on the east side of the same edge. No floor joins it to the hall. The step between its two ends at u 304, v 290 to 299 is a drop of 12 yalm.",b(289,289,320,320)),
("ne-stairs",[C,D,R],"The north-east stairs start at 160 on the chamber's west side and climb by north and east to 172 in the south, where they go on to 158/3. Their last turn lies over the chamber's own floor (159.4 to 160). The hall trim shows that floor and the outer part of the stairs, the upper trim the whole stairs but for the first steps at u 290 to 300, v 205 to 208, under a strip of ceiling there; the hall trim shows those. The white crescent in the hall trim is where the cut meets the stairs' inner edge, no hole in the floor.",b(289,193,319,223)),
("sw-stairs",[C,D],"The south-west stairs go down from the chamber (160) by north to 156 on the west side, where the data is cut: the way goes on to 158/1. The straight edge at v 304, u 194 to 203 is that cut, not a wall. The loose strips south-west of it are the foot of the wall round the part that belongs to 158/1.",b(193,289,223,319)),
("ceiling-rims",[C,R],"The four squares at 175.4 (brief: P4 to P7, crosses the floor) are no bridges. They are rims round four round holes in the hall's ceiling and part of the floor above, which is on 158/3. The upper trim shows them because the data counts them as floor. Under them the hall's floor runs on, open and without walls, so bars or dashed walls there would mislead.",b(243,243,269,269)),
("upper-trim-lines",[C],"In the upper trim only the north-east stairs and the four ceiling rims matter. The rest of its picture is ceiling, and the wall lines there are stray.",b(193,193,320,320)),
("pillars",[C,R],"Eight thin pillars stand in the hall. The cut takes their upper part; only the foot rings show. The game map does not draw them.",b(234,236,276,276)),
("wall-shoulders",[C,R],"Pieces P17, P18, P27 to P30 and the smaller ones beside them at the corridor mouths are bulges of the rock wall 5 to 8 yalm over the floor, marked as no floor. They are no upper level to draw.",b(211,215,296,301)),
("outer-outline",[D,C,R],"The large pale outline round the floor on the game map (about u 122 to 389, v 122 to 389) has no geometry in this map's data, so no trim shows it and no wall line follows it.",b(122,122,389,389)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 158/2, Upper Delkfutt's Tower, round r0

The cover passes: hall 99.1%, upper 99.96%, all floor 98.9%. No patch of 20 square map units or more is missing.

## Trims

- **hall**: the hall, its three corridors and the four round chambers with their stairs. Everything more than 2 yalm over the floor is cut: ceilings, the floor above, pillars and the leaning corridor walls. With 3 yalm the walls still hid the corridors' edges, and the cover of all floor stayed under 98%.
- **upper**: floor over other floor. This is the last turn of the north-east stairs, up to 172.8, and four rims at 175.4 round holes in the hall's ceiling. The rest of its picture is ceiling.

## Marked as no floor

Wall shoulders over the corridor mouths, 5 to 8 yalm up (164.5 to 168.5): 72.8 square map units. The 3D view shows bulges of the rock wall with no way up. Without this mark the first cover runs, which also left out the edges of the stairs, stopped at 97.8%.

## What still hides

Strips along the outer wall of the stairs, in the north-east, south-east and south-west chambers. There the data has a second, lower floor under the steps, mostly behind the wall.

## Unsure

- The south-east chamber (`se-chamber`) is in the data but not on the game map. I kept it, because its stairs are floor people walk on.
- The four ceiling rims (`ceiling-rims`) belong by sense to 158/3. I left them as floor in the upper trim and did not mark them away.
- That the wall shoulders cannot be reached is judged from the 3D view; the data counts them as reached.

## Remarks and findings

None this round.
""")
