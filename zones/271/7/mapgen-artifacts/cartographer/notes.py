import json
H=[
("cliff",["decorator","reviewer"],"ledge-1 is a cliff of about 10 yalms across the whole tunnel: west of it the floor lies at -20, east of it at -10. The game map does not draw it. The floor is in two pieces there on purpose. A strand of climbing ivy hangs down the middle of its face at (1056, 1088) from the top edge to the foot. Whether people climb it up, down or both ways is not in the data, so do not take it for a one-way drop without other proof.",{"box":[1032,1064,1080,1112]},False),
("north-west-tunnel",["reviewer"],"The tunnel to 271/2 slopes from -20 down to -30. Both its walls stand up to 4 px inside the traced lines, nearer the foot of the rock: the steep rock banks along its sides are 3 to 5 yalms high and no floor.",{"box":[850,924,896,966]},False),
("rock-ledges",["reviewer"],"The wall bends in at (856, 1163) and (1172, 887), where rock juts out of it. The game map draws a smooth wall at both.",{"box":[844,872,1184,1176]},False),
("tunnel-door",["decorator","reviewer"],"Door _pi7 stands across the tunnel at (928, 1056). The floor goes on through it, so the tunnel is drawn open and there is no room.",{"feature":"door._pi7"},False),
("game-map-offset",["decorator","reviewer"],"Many walls of the game map lie about 8 px east or south of the drawing, others fit. The drawing follows the measured floor, so its tunnels are a little narrower than on the game map.",{"box":[828,856,1260,1256]},False),
("drops-without-line",["reviewer"],"svgq.py finish still lists drops of up to 1.9 yalms with no line. As far as the pictures show they are clumps of mushrooms, the frame of door _pi7 and low banks at the foot of the walls, not ledges across the floor.",{"box":[844,872,1216,1230]},False)]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a,_ in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: Cirdas Caverns [U], map 271/7, round r0

First drawing. There were no remarks and no findings.

## What I drew

- One cave with natural walls and natural floor, from the six traced lines. The four gaps the surveyor named (wall-gaps) are closed.
- The four passages, to 271/2, 271/8, 271/11 and 271/12, are open. The traced lines that ran across the first two are cut. The floor goes on about 32 px past each, in the direction the zone's geometry shows.
- A ledge for the cliff of about 10 yalms across the south-east tunnel at x 1055 (cliff-with-ivy). The game map does not draw it.
- The tunnel is open at door _pi7.

## Moved or left out on purpose

- The walls of the north-west tunnel stand up to 4 px inside the traced lines, at the foot of its steep rock banks.
- The rock that juts out at (1172, 887) is drawn 3 px shallower than traced, as the heights show it.
- Roots, mushrooms and low banks along the walls have no line. `svgq.py finish` still lists drops of up to 1.9 yalms there; I went by the pictures as a whole and did not view each one in 3D.

## Unsure

- Whether people climb the ivy at (1056, 1088) up, down or both ways.
- The game map lies up to about 8 px off the data in places. I followed the data.
- The two sides of the cliff have the same floor tone in the preview, as mapgen's steps of tone are 15 yalms. I set no heights. If the upper side should be lighter, `mg tone` can do it.
""")
