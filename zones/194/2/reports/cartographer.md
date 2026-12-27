# Cartographer, map 194/2, round r0

There was no feedback and there were no findings.

## Drawn
- Both wings, the middle chamber, the three corridors and all 14 cells, on the traced lines. The wall niches round the half pillars are ruled straight. The corridor walls the trace leaves out are added.
- The way north of the west wing (corridor, square room, corridor, round chamber), which the game map does not show. It is walkable floor behind door `_5e0`.
- Six machine platforms, each open at its steps, and the two pillars in the wings.
- The way past the exit to East Sarutabaruta, from y 850 to y 922.

## Moved or left out on purpose
- The cells reach up to the corridor wall, 4 px longer than their real floor: the wall between is too thin for two lines. Each pair of cells shares one straight outer wall with the end of its corridor, up to 1 px off.
- The platform in the middle chamber is joined to the north wall. The strip behind it is 2 px wide.
- The cross hall past the exit (y 922 to 934) is left out. The game map fades the way out before it.
- The small traced square in the round chamber is part of the machine and is left out.
- Door `_neo` is closed: no floor of this map lies behind it.

## What the checks still report
- 10 loose ends: the open sides of five platforms. They are meant.
- 1 door shut: `_neo`. It is meant.
- 34 drops with no line: the sides of the platform steps, the machine in the round chamber, small raised things in the cells, and trim along the walls of the south stairs. None is a ledge on the way.

## Unsure
- Whether the two pillars should show, as the game map leaves them out. They are just large enough for the rule (14 square yalms).
- Whether the cells should be rooms. They lie behind doors, but the game map draws them as street and the data lists no rooms.
- Whether the way north should be drawn like the rest, as the game map hides it.
- The opening at door `_5e0` shows about as wide as the corridor, 9 px in place of 7: compose drops wall stubs that short.
