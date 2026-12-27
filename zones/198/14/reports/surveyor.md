# Report: map 198/14, round r0

There was no feedback and there are no findings.

**One trim, `chamber`.** The map is one way from map 198/16, a door, a small anteroom and a round chamber, all with their floor at about -20 yalms. No walkable floor lies over other floor.

What it removes, and why:

- Everything above -17: the ceilings and the dome. They hid 95% of the floor.
- The door leaf `_5i1`: a door is an opening.
- The machine in the middle of the chamber: the floor goes on under it, and the game map does not draw it.

Not floor: the sill and niches in the chamber's wall, about 4 yalms up. In the 3D view no ramp or stair leads there. The brief lists them as level 1.

**Cover:** passes, 99.4% visible, and no patch of 20 square map units or more is left out.

**Wall lines:** the defaults gave 3 lines and almost nothing round the chamber. `shortest_line_yalm` 4 and `cliff_drop_yalm` 0.5 give 5 lines and most of the east side. The north, south and parts of the west side still have no line; `handoff.json` tells the cartographer to take them from the picture.

## Unsure of

- The machine (mesh `dupricater`) could be a landmark. I removed it because the game map leaves it out; the editors may want it drawn.
- That nobody reaches the sill is my reading of the 3D view. The cover's data counts part of it as reached.
