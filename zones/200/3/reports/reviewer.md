# Report, review r0 of map 200/3

No findings. All 10 cells were looked at against the heights, the texture and the game map.

## Unsure

- **East end, (1280, 1056).** The brief gives a passage to 200/14 and the walkable data runs on, so the map is open there. The zone's geometry shows a brick wall right across, and the game map closes the corridor. I kept it open (E-01, R-07). Somebody who knows the place in the game could say whether people get through; if not, the end should be closed.
- **Furnace, (1184, 858).** The game map does not draw it. It is large, reaches the ceiling and people walk round it, so I let it stay.
- **Rock pillar, (947, 990).** It is about 12 by 2 px in the texture, longer than the 3 by 2 px of the handoffs. By my estimate it is still under the 9 square yalms of W-08, and the game map leaves it out, so no line is asked for.

## Checks

- lint names one loose end, wall-1 at (991, 991): the rock spur between two ways, also on the game map.
- drops names one spot, (1194, 851): the foot of a pillar in the furnace room, not a ledge.
- reach, doors, labels, leaders and decor-check are OK. The map has no labels: the game map prints none, and there are no exits.
- The laid floor has one tone from end to end. The heights differ by about 13 yalm, less than one step of tone (15 yalm) from the main floor either way.
