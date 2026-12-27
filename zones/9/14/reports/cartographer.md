# Report, map 9/14, r0 (regeneration ticket)

The ticket asks for the style guide of today. There were no remarks and no open findings for the cartographer.

## Changed

- Holes (W-11): the eight small squares were already marked as holes, but the floor still ran on under them. It is now cut out along each line. compose fills them.
- Ways past the edge (E-02, E-03): the southeast corridor's end and the two stairs from the hall down to 9/15 were 16 and 22 px long; they are now 34 px each and fade out.
- The two stairs are marked as not covered. compose had dashed their sides, but only the hall's own high ceiling is over them (seen in 3D).

## Looked at and left

- Walls, doorways and laid floor already fit the guide: straight built lines, true door widths, pilasters left out. No line was moved.
- The great hall's middle has no floor and no hole mark. It is the lower part of the hall, on map 9/15, and stairs lead down to it. The game map fills the whole square.
- The warp platform keeps its line, open at the steps. `lint` lists its two short ends; they are meant.
- The rubble in the southeast corridor has no line. `drops` lists two drops there; the game map draws the corridor through.
- `reach` names the way to 9/13 at (902, 928): that is a door at -16, far above this floor.

## For others

- compose: its fade also cuts a gap in the hall's west and east walls, at about y 995 to 1012, although the walls are unbroken in the drawing.
- decorator: the red arrows at the eight holes go (E-09); the hall has four flights of stairs.
- Labels are the decorator's; nothing was done on them here.

## Unsure

- Whether the hall's open middle should stay bare. By the letter of W-11 it could be read as a hole, but the stairs make it a way down.
- Whether people can climb past the rubble: not tested.
- The corridor past x 1280 rests on the game map only.
