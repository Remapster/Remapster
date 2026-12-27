# Pso'Xja, map 9/4: survey

Run for the regeneration ticket: bring the drawing to the style guide of today. No feedback and no open findings to answer.

## Trims

`trim.json` is unchanged. I checked both trims again against the style guide's pages on floor, exits and dungeons, and found nothing to change.

- `cross`: what the game map draws. Four arms of square rooms and the round hall between them, at about -16 yalms. One cut at -14 takes the ceilings, the roofs of the four lift cages and the walls from 2 yalms up.
- `pit`: the foot of the round hall, at -32, under the hall's ledges, bridge and platform. One cut at -20. It also shows the four lift shaft bottoms.

## Cover

Passes: cross 0.9997, pit 0.9966, whole floor 0.9865. 0.0123 of the floor is in no trim's target. The last run put nearly all of it at +16 to +20 along the room walls, over 30 yalms above these rooms; I did not go through it again.

"Floor no picture shows" lists one place: the invisible disc at -16.8 across the round hall. Nothing is drawn there, so no trim can show it.

## Wall lines

Previewed on both trims with the default settings. Rooms and doorways are clean. In the round hall the lines are in pieces near the pillars, as before; the handoff says how they run on.

## For the ticket

What I could add for the next roles, in `handoff.json`:

- `hall-ledges` (new): the four ledges, their parapets, and which one the bridge starts from.
- `pit-under-hall`: the foot of the hall is a floor below, and only the lift shaft in the middle has no floor here.
- `laid-floor` (new): all floor is laid stone.
- `lift-rooms`: goes to the decorator too now, and says not to draw the shaft bottoms.

Walls, exits and labels themselves belong to the other roles. The style guide's pages on walls and labels are not in this folder, so I did not check against them.

## Unsure

- Whether players can stand on the invisible disc at -16.8, over the pit. The data says they reach it; the 3D view shows open air.
- The shaft bottoms count as walkable in the data. They look like the space under a lift, so I advise not to draw them. They are not marked `notfloor`.
