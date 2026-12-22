# Upper Jeuno (244), map 1: cartographer, round 1

No notes and no findings this round.

## What I drew

- **Street** (`street`, floor-11): the walkable floor of level 0 from the measured outline. I cut it at the exits z6s0, z6s2, z6s4 and zmro. I filled the small holes, since planters and fountains are floor too. I left out the shop floors and simplified the edges into ruled runs along the town's two axes (60° and 150°). Three real voids are holes with walls round them: the plaza pillar (wall-37), the gap between buildings in the north-east cross street (wall-38) and the 12-yalm light well west of room 445 (wall-39).
- **Walls**: they follow the edge of the cleaned street floor. I looked at each stretch against the texture and height maps. Where a traced line ran along a stretch, the stretch keeps that line's id. I removed edges that doubled a shop outline: the rim west of room 448, the jogs along rooms 444 and 451/450, and the yard's north-east side. Where the floor edge was a jog, I closed the corners onto the room outlines.
- **Sunken stable yard** (`stables-yard`): a ring wall round the 8-yalm drop. It is open at the top of the steps and at door _6s6. A rail (wall-36) runs along the steps, and the steps themselves are floor-12 on `floor-L1`. I took them to be the piece P4.
- **Rooms 443-452**: one ruled rectangle each, fitted to the room's floor along the town axes and open at its doors. The doors report says all eleven are open at the right width. Room 452 also covers the floor behind door _6s2. Room 446 is two wings, with doors _6s8 and _6sb.
- **Context** (`beyond-exits`): the road north-west past Batallia Downs' exit (with its sunken side channel), the curved ramp and bridge south-west toward Lower Jeuno, and the short bridge east toward Ru'Lude Gardens. Nothing past the Mog House exit.

## Left out on purpose

- The tower rings in the south-east, and the plank strip at (989-1043, 1531-1667) south of the Lower Jeuno arc: these are tower pieces no path reaches. The arc piece (1214-1374, 1249-1297) is left out for the same reason.
- The high pieces past z6s2 at 82-89 yalms: the texture map does not show them.
- The lower plank walkway west of room 448 (around 686-791, 830-921), at -2.5 yalms: no path reaches it.

## Unsure

- **P4**: the brief calls it a piece crossing the street. I drew only the stable steps as `floor-L1`, and the box it gives does not quite match them.
- **Door _6sb (room 446)**: the height map shows no walkable floor straight in front of it.
- **The gate**: the narrow rims round the two gate towers in the north-west are drawn as walkable lanes, because they are in the floor data.
- **The north-east cross street**: it sits about 1.5 yalms below the main street, along short steps. I drew no line there, taking them for steps.
- Some wall runs still have small jogs: the north-east cross street, the approach to the tower plaza, and the gate.
