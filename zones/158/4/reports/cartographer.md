# Upper Delkfutt's Tower, map 158/4, round r1

## Findings
- F002, fixed: the floor is laid floor, and both walls are built and drawn as clean circles. The shaft keeps its pit mark.

## The drawing
- One area, the spiral ramp in H-8. The four turns lie exactly over each other and are drawn once, on `floor-L3`.
- Outer wall: a circle of 53 px round (1024, 1024). The wall foot in the data lies 50 to 56 px from there. The game map's circle is about 4 to 5 px larger; the size follows the data (M-03).
- Shaft edge: not traced, so drawn on the measured kerb, 20 px from the centre. It is a pit (W-12), as the view of the whole zone shows no floor under it.
- The traced line at the seam (u 1024) and the short strokes on the ramp are cuts of the data, and are left out. `svgq.py finish` still lists the seam as a drop, once per turn.
- The large lobed outline of the game map has no wall or floor in the data, and is left to the decorator.

## Corrected
- My r0 handoff said the ramp has no steps. That was wrong: the top turn rises in steps of about 0.25 yalm, seen in the heights and in 3D.

## Unsure
- F003 (decorator) asks to take the step lines out because there is "not a single step". The data shows low steps, as F001 said. The reviewer should settle it.
- The passages: the brief's heights of 81.2 and 78.7 yalm match neither end of the ramp (48 and 112).
