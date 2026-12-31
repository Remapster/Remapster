# Nyzul Isle 77/6, cartographer, round r0

There were no remarks, no findings and no game map; shapes come from the texture map, the height map and the traced lines.

## Drawn
- 25 square rooms, 3 large halls, 8 stair corridors and 10 bends, all laid floor with built walls. The map is modular, so alike pieces have the same drawing (`scratch/build.py` makes it).
- 55 openings between them, 14 px between the wall lines. Each was checked against the traced lines: the only ones a traced line crosses are the 15 doors of the brief, which are drawn open.
- Partition walls in eight rooms, and the central pillar of each hall.

## Closed or left out on purpose
- F-8 to G-8 and K-8 to L-8: closed, as solid wall stands there. Seen in 3D from both sides at the first and from L-8 at the second; the traced lines are unbroken at both.
- Six false doors on the outside: closed.
- Small nooks at pillars, and drops of at most 0.8 yalm at pillar feet: no line.
- The outer walls of the bends are about 2 px further in than traced.
- Heights for the floor colours: not set. West (4 yalm) and east (0 yalm) look nearly alike.

## Unsure
- Whether some of the 15 doors stay shut in the game. They are drawn open, as the brief asks.
- Whether west and east should differ more in tone; the stairs may be enough.
