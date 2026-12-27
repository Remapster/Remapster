# Report, map 194/4, r0

There were no findings and no feedback.

- **Walls**: from the traced lines, straightened. The small half-round wall pillars are left out as nooks. The gaps on both flights of stairs, behind the north-west device and at door _5eb are closed.
- **Exit**: open at y 1006; the way past it runs straight north to y 920, as on the game map. The cross corridor beyond is left out.
- **East part**: the large hall, the chamber and the round chamber are drawn, though the game map lacks them.
- **Devices**: six platforms on the upper level, with a ledge on three sides, open where the steps go up. `svgq.py lint` calls these ends loose; that is meant.
- **Hall**: its corners are plain diagonals, its four pillars plain squares.
- **Machine**: no outline, floor under it; the decorator adds the landmark.

## Unsure

- Two gates of bars stand across the corridors at (992, 1023) and (1120, 1088). They are not in the list of doors, and the walkable floor runs through them. I left both ways open.
- The frames of doors _5e6 and _5e7 are drawn as wall ends 2 px long; they hardly show at this scale, and lint calls them stubs.
