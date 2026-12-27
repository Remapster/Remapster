# Report: 192/2, round r0

First drawing. There was no feedback and there were no findings.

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
- `drops` still lists places without a line. The ones I looked at are furniture, the dome and rock beside a wall that is drawn.

## Unsure

- Whether the editors want the pillars and machines in the hall, or the empty hall of the game map.
- Whether the dwelling should be a room: it lies behind a door, but the game lists no room there.
