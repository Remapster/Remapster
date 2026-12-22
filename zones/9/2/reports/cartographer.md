# Notes, map 9/2, round 1

No notes and no findings to answer.

- Rooms, small passages between them, corridors and the entrance follow the traced walls and the game's map. The double walls between a room and its passage (2 px apart) are one line.
- Left out: the half-round pillars along the corridors, door jambs and arches, as on the game's map.
- The corridors' sloping sides, which the trace lacks, are drawn straight between its ends.
- Added to the game's map: the storeys of the round shaft, the two rooms under rooms (dashed, 4 px inside their true walls so that they show) and the holes in the floors above them.
- The entrance corridor ends at the zone line, y 816. The bend to the east past it is left out: the game's map leads straight north.
- Heights for the shading: main floor -16, lowest -76, highest 44, so that -32, -16 and 0 each get their own tone.

Unsure of:
- whether the inset dashed rooms read better than a line at their true place;
- whether the dashed lines under the south stair are more than the map needs.

`scratch/draw.py` writes the whole drawing; run it with mgpy, then set the heights with `mg tone` again.
