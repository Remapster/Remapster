# Ve'Lugannon Palace 177/4, cartographer, r0

First drawing: main hall, north and south corridors, oval room, four cells, west chamber, and the ramp with the passage to 177/1. There were no findings and no feedback.

## Round r1
- F001, fixed: the four cells are straight-edged crosses after the traced walls, no longer rounds. Their openings are unchanged. Nothing else in the drawing changed.

## Moved or left out on purpose
- Walls run straight past the small pillars and nooks along them (W-07), as on the game map.
- Left out: the six pillars of the hall, the four tubes at the oval room, the ledges on the ramp's wall (P358, P360), and the traced lines round the blank floor of the oval room.
- The oval room is drawn whole as floor, though no picture shows its middle.
- Its north and south doorways are drawn at their true width, 12 px. The game map and the walkable data show them as wide as the corridor (R-06).

## Unsure
- The four cells and the west chamber are floor with walls, not rooms: the data lists no rooms, and the game map draws them like the corridor. By R-01 alone they could be rooms.
- The height tone is almost even along the ramp, although it climbs 16 yalm. I left the tone's heights as mapgen sets them.
- The ramp has shallow, worn steps in 3D, which the game map does not draw. Left as plain floor and handed to the decorator.

## Reports of the tools
- `lint` names the two short jambs of the west door (_mxd): they are meant.
- `drops` names spots at the tubes and at the ledges on the ramp's wall. None is an edge of walked floor that needs a line.
