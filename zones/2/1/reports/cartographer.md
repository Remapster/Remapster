# Carpenters' Landing, map 2/1: cartographer

## Round r0, second run
- river-course: done. The river's course, both arms and the islands are traced from the game map. The arms meet at K-11 and the river leads on to L-12. In the north-west it now runs up to H-4, and the south arm ends at H-11, as on the game map. The floors and shores of the landings keep the data; the new banks start at their corners.
- east-bank-strips: done. The strips of land along the east bank are gone; one shore line runs from the north to L-12.

## What follows from it
- The islands and the north bank have lost their floor too and are bare paper, as on the game map. The remarks do not ask for this in words. Their floor in the data does not fit the game map's shapes, and nobody is known to walk there.
- Their lines are no longer paler: they are coast (S-04).
- The two small coves in the river at H-7 and H-10 are gone; the game map has other shapes there.
- A small island at H-5 and the winding channel between the islands at I-7 and I-8 are new, from the game map.
- Where a label's leader crosses a shore on the game map, the line is carried on by eye: at (1285,925), (1220,985), (1345,1200) and (1428,1123).

## Unchanged
- The landings with their piers, knolls and the ledge on the southern Newtpool landing, the coves beside them, the tunnels and the two exits.
- Left out as before: the barges, floating logs, log piles, and slopes over 15 yalms.

## The checks
- `svgq.py finish` still lists points. The loose ends are the river's three open ends and the ledge's end. The two doors belong to the barges. I looked at the list of drops only as far as its 40 tallest; the landings are as they were in the last run.

## Unsure
- Whether the islands and far banks are really out of reach; the data does not tell. If people can walk there, they need floor again.
- North of y 608 the river follows this game map alone. It should be compared with map 2/2 once that is drawn.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
- The coves at (975,930), (960,990) and (1025,1185) join the landings in the walkable data and stay floor, but are bare on the game map.
