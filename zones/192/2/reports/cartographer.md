# Report: 192/2, round r1

## This round

- F001, fixed: the gallery in the dwelling has its ledge, open at the steps and at the way in from the door. In r0 I took these drops for furniture, which was wrong.
- The ledge goes on to the outer rock wall on both sides of the way in, a few px further than F001 asks.
- Nothing else in the drawing changed.

The rest describes the whole drawing, begun in r0.

## Drawn

- The hall, its corridors and the chambers in the south: laid floor, straight walls.
- The caves: natural floor and walls. Where laid stone meets a built wall, a paved strip and a straight wall.
- The three ways to maps 1 and 3 run on 32 px.
- Parts the game map leaves out: the dwelling in the west and the chambers south of the hall.
- Six pillars and the six machines in the hall, which the game map leaves out as well.

## Moved or left out on purpose

- Cave walls are simplified; most lie within 3 px of the traced lines.
- The gap in the traced walls of the sloping corridor is closed.
- Left out: half-columns along the walls, furniture and alcoves of the dwelling, the dome in the round chamber.
- Four doors have no jambs, as they are nearly as wide as their corridors.
- P9 and P10 in the brief are the tops of the two middle machines, not bars that cross the floor. They are plain floor with ledges.

## Checks

- `reach` is fine. `lint` names four loose ends: the openings for the stairs at the two middle machines.
- `doors` names three doors without a line: the ones without jambs.
- `drops` still lists places without a line. The three tallest are bulges of the rock, 2 to 5 px deep, against walls that are drawn. The others are up to about 2 yalms: the machines, the dome and small rock at the cave walls.

## Unsure

- Whether the editors want the pillars and machines in the hall, or the empty hall of the game map.
- Whether the dwelling should be a room: it lies behind a door, but the game lists no room there.
