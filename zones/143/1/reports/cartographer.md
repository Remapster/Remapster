# Report, map 143/1, round r1

## This round
- F001: right, and fixed. Four tunnels now end in a rounded wall on each side of a heap of rock, at (928,972), (968,992), (992,907) and (1148,992). The floor between the ends is out. In r0 I took the floor under the rock for a way through.
- The fifth heap, at (972,1056), stays open because the game map leaves a gap there. In the data it blocks the tunnel as much as the others.
- Every part of the mine can still be reached, also in a test with the fifth heap closed.

## What I did
- Walls follow the edge of the walkable floor, with few points. All ground is rock, so all walls are natural, except the lift platform.
- Exit to North Gustaberg and both passages to 143/2 are open. The traced point that closed the north-east passage is gone.
- The water has a line along each bank and an open end in the north.
- Ledges in both upper caves, at the west end of the big hall and between the south hall and the water hall.

## On purpose
- The exit tunnel ends at about (800,1080), as on the game map. The data goes on to (768,1120).
- The tower and pier beside the lift are left to the decorator.
- No line at a step of 1.5 yalm in the big hall, at (960,865), nor at a small shelf in the south-east corner of the water hall, at (1141,1088).
- Two gaps in the cave ledges, at (849,813) and (1197,880), are drawn 2 to 4 px wider than measured, so that the way up shows.

## Unsure
- Whether people get past the heap at (972,1056), and so whether the straight way from the exit to the water hall is open. Nobody has tried any of the five in the game.
- Whether people can jump from the south hall down to the water hall.
- The heights are left as mapgen set them. The upper caves and the south hall, 8 to 16 yalm up, hardly look lighter than the rest.

## Checks
reach and doors are fine. lint names only ends of ledges that stop in the open. The drops still listed are the tower, the boulders, low shelves and the part of the exit tunnel that is left out.
