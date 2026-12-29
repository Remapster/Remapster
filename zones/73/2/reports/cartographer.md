# Zhayolm Remnants, map 73/2: cartographer, round r0

There were no remarks and no findings.

## Drawn
- Four halls, four corridors and the middle room, as laid floor with built walls. The corridors are one shape turned four times, and the two north halls share one shape.
- The drop of 4.5 yalms at the north end of both north halls, with its round balcony, as a ledge. The game map does not show it.
- The twelve narrow doorways, which the game map leaves out. All four doors of the data are open.

## Moved or left out on purpose
- Each doorway is one wall line with a gap, though the wall is about 3 yalms thick.
- The middle room's walls are moved out by up to 2 px to join the corridors.
- Left out: the terrace and parapet north of the arcade, the arcade's pillars, two small round things in each sunken end, cornices, pillar bases and the low platforms.

## Checks
- `lint` and `doors` find nothing.
- `reach` names three islands: the main floor, as the map has no exits, and the two sunken ends.
- `drops` still names 40 places beside walked floor, the tallest 1.8 yalms. Going by their positions, they are pillar bases along the walls and the four posts of the middle platform; the arcade pillars and the terrace make up most of the rest of the list. None needs a line.

## Unsure
- Whether players can get down to the sunken north ends. If they cannot, those walls should be paler (F-03).
- Whether the doorways should show the thickness of the wall.
