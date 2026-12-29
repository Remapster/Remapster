# Report: Cirdas Caverns [U], map 271/7, round r0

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
