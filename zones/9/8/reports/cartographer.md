# Map 9/8

## This run: to the style guide of today

- **Walls**: all laid stone, so all stay straight `rm-s-wall_built` (W-01, W-02). The hub's four wall pieces are now drawn as smooth curves; before, the finished map showed them with visible corners. They stay within about 0.4 px of the old circle.
- **Exit to Beaucedine Glacier**: the sides of the way past the zone line are solid and fade out, no longer dashed (E-02). compose took the tower's own ceiling for something lying over the way; the game's map draws the way open.
- **Floors**: laid floor throughout, already right. No change.
- **Holes and pits**: the data has none here, so nothing is marked.
- **Labels and stairs** are the decorator's. Where the stairs are is in the handoff.
- Nothing else is moved.

## Remarks

- `narrow-doorways`: still followed. The seven measured doorways are 10 px wide; the loops are as they were.

No findings to answer.

## For the editors

- The surveyor has now measured the loops in another copy of the tower. The far leg of each loop also has a doorway about 10 px wide there: at (1082,928), (928,966) and (1120,1082). The style guide (R-06) wants a doorway at its true width; `narrow-doorways` says to leave the loops as they are, because they had no measured geometry. I followed the remark. Should these three be narrow too?

## Left out or moved on purpose

- The walls that close three rooms in this map's data (y 890, x 890, x 1158): the game's map and the other copy of the tower have the long rooms.
- Hall pillars, steps of 0.25 yalm, and the staircase past the zone line.
- Traced pieces `wall-te9d4e` and `wall-t82102` are part of the long staircase walls; `wall-t3570a` (corner past the exit) and `wall-tcb648` (a pillar) are not drawn.

## Unsure

- The three far doorways, as above.
- The 3 px wall line takes about 3 px off each doorway's clear opening on the finished map.
