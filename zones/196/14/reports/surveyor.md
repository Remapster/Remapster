# Survey of map 196/14, Gusgen Mines, round r0

The map is one small round chamber with a machine in it, and an anteroom south of it that ends at a door.

## The trim

One trim, `chamber`, is enough, as there is only one floor (39.6 to 40 yalms).

- `cut` at 43.3 yalms: takes away the vaults of both spaces and the upper part of the machine.
- `notfloor` from 41.8 yalms up: the ledges in the walls and the top of the machine. They are 2 yalms or more over the floor, and I saw no stairs or ramp up to them. Without this the cover fails, at 90% of the whole floor.
- `shortest_line_yalm` 4 instead of 8: the wall lines grow from 163 to 232 px, most of it round wall. It also brings one false spike in the east.

The cover passes with 98.9%. No patch of floor of 20 square map units or more is missing. What stays hidden is small: bits beside the machine and at the pillars.

## Feedback and findings

None in this round.

## Unsure

- The round wall is still traced only in parts. I tried other tracing settings and four other cut heights; none closed it. The cartographer has to complete it (`round-wall`).
- The machine is cut open, so floor shows inside it. Whether it is drawn as a landmark is for the later roles; the game map does not show it (`machine`).
- The game map draws the way south longer than this map's data goes (`longer-way-on-game-map`).
- That the ledges cannot be reached is judged from the 3D views and the heights, not from the game.
