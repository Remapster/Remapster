import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is true to the data and close to the game map: all caves, tunnels and the nine passages are there, walls join, and every spot can be reached. The one-way arrow at the drop in H-9 is too large for its tunnel. Eight deep clefts in the floor are not drawn, two of them in tunnels: how to show those is for the editors."
d['coverage'].update({
"F-7":"tunnel and mouth of the big cave right; a cleft 9 yalms deep at 729,931 is not drawn, see the finding",
"J-8":"fork right; the same kind of cleft at 1305,995 is not drawn, see the finding",
"K-8":"cave right; edge cleft at 1420,1012 not drawn, see the finding",
"K-9":"den behind _5i0 right: opening about 6 px clear for a door of 3 px, which would close under the ink; the other six door ids sit on chests and crates; junction to the east right"})
d['new']=[
{"role":"compose","cell":"H-9/c1","box":[968,1098,1070,1136],"ids":["drop-arrow"],"severity":"medium","category":"readability",
 "title":"The one-way arrow is too large for its tunnel and fades the walls",
 "text":"The drop is real: the ground falls from about -18 to -25.5 yalms at x 1007, over the whole width, so the ledge and an arrow pointing east are right (E-09). But the head is about 21 px wide in a tunnel of 16 to 20 px. One wing lies over the north wall (wall-t6f365.1), and the stencil's light border bleaches both walls and the ledge to about half strength from x 985 to 1060. E-09 wants room round the head, and L-06 says a halo takes away no line. No place on this edge avoids it: farther east the head meets the walls of the tunnel mouth at x 1064. Right would be a smaller arrow for narrow ways, or its light border under the wall lines, so that walls and ledge keep their full ink."},
{"role":"data","cell":"F-7/a4","box":[722,922,736,940],"ids":[],"severity":"medium","category":"missing",
 "title":"Two deep clefts in tunnels are not shown: the editors decide how",
 "text":"At 729,931 and, with the same shape, at 1305,995 (box 1298 986 1312 1004) the tunnel floor has a cleft about 7 by 14 px. The height map falls from about -19 to -28 yalms there. Only a rim of about 1 to 3 px is left at each side, at floor height. W-05 and W-12 ask for a line and a pit fill. Drawn so, the pit would touch both walls and the tunnel would read as closed, which is why the cartographer left it out; the game map runs the tunnel straight on. The data does not settle whether players walk round it, fall in or can climb out. Someone who knows the place in the game should say, and choose between a small pit and nothing. Also in: J-8."},
{"role":"cartographer","cell":"H-4/b4","box":[1004,558,1018,572],"ids":[],"severity":"low","category":"missing",
 "title":"Six clefts at the edges of caves have no pit",
 "text":"The cave floor has six clefts of about 12 by 5 px, 4 to 5 yalms deep (-20 to -24.6), at 1012,564 and 1036,564 (H-4), 948,628 and 948,652 (G-5), 1420,1012 (K-8) and 948,1164 (G-9). The texture shows them as black slits. W-05 asks for a line at a drop people cannot walk up, and W-12 for a filled pit; that the game map leaves them out is no reason under these rules. They stand clear of the ways, so nothing would be closed. Right would be one closed natural line round each, marked data-pit=\"1\", with the floor taken out, if you find their sides too steep to climb; if people can walk out of them, say so and leave them."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 198/16 (Maze of Shakhrami)

All 30 cells were looked at beside the heights, the texture and the game map. The map is true to the data; reach and lint find nothing.

## Findings

- For compose, medium: the one-way arrow in H-9 is wider than its tunnel, and its light border fades the walls.
- For the editors (data), medium: two clefts 9 yalms deep in the tunnels at 729,931 and 1305,995 are not shown.
- For the cartographer, low: six smaller clefts at the edges of caves have no pit.

## Unsure

- Whether players walk round the two tunnel clefts, fall in or can climb out. The walkable floor covers them, but it covers the 6 to 7 yalm drop in H-9 as well, so it proves nothing.
- Whether the six edge clefts can be walked out of. I measured their depth, not every side.

## Looked at and left

- Door checks: _5i0 is open, wider than the true door because 3 px would close under the ink. The other six ids sit on chests and crates in the den.
- Most of the 215 drops the tool lists: I looked at them in the cell pictures, not one by one. Those I saw are rock at the foot of walls, pillars, bones and shells.
- The way east to 198/14 (L-10) is in the data and not on the game map; drawn open is right.
- The giant shells in K-10 are not on the game map, so leaving them out is no fault. The editors may want them as a landmark.
""")
