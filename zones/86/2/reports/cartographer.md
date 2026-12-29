# Everbloom Hollow, map 86/2: cartographer, r0

There were no remarks and no findings.

## What I drew
- One cave on level 0: natural floor, natural walls, and the rock pillar in the west chamber as a closed wall.
- The wall lines start from the traced ones, with fewer points, moved a little to the rock's edge in the pictures.
- The passages to 86/1, 86/7 and 86/3 are open, each with 36 px of floor past it.

## Moved or left out on purpose
- `pool-is-floor`: the floor runs through the north-east hollow. The false traced lines round it are gone, and the west side of the passage to 86/3 has a wall of its own (`wall-1`).
- `side-holes`: the wall runs past the four dark holes.
- Low rock steps and boulders inside the cave have no line, as on the game map. `svgq.py finish` still lists 22 such drops without a line, the tallest 1.6 yalm.
- The tiny level 1 piece at about (931, 1028) is the top of a boulder: it is not drawn as a level of its own.

## Unsure
- The passages: the game map draws a closed rim at all three, and a rock slab fills each in 3D. I followed the brief, which lists them as doors.
- The low rock steps: the style guide (W-05) asks for a line at about 1 yalm. A reviewer may want the longer ones drawn.
- The ways past the passages are straight. I did not measure the floor of the neighbour maps.
