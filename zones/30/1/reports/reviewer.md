# Report, review r0 of map 30/1

All 41 cells looked at. Two faults must be put right, both in the north valley (G-7): a way that does not exist, and floor over open air. Two more are small.

## Unsure

- **Exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. This is for the editors.
- **Small islands.** The data has no walkable floor on them, and they are drawn with full lines. If players cannot get there, F-03 asks for paler lines. The game map fills them like the big island, so I left them.
- **West islet** (islet-west). It is only on the game map, which fills it as land. Here it has a pale outline and no floor (S-02, F-04). I let it stand.
- **North-east scrap** at (1508, 868), about 175 square yalms of walkable floor at the data's edge, is left out. Nothing leads to it, so I raised nothing.

## The tools' lists

- **lint**: 13 loose ends. Eleven are open ends in the north, where the data stops, and are right. Two are blunt ends in the finding, which has two more that lint does not list.
- **reach**: 20 islands, all meant. I measured the joins of the valleys and the shelves: steps of 3 yalms and more, or cliffs. The missing split in the north valley is not in its list.
- **drops**: 177 beside walked floor. The tallest sit at the island's rim, where the line is a few px off a ragged cliff. The larger misses are in the findings.
- **doors, labels, leaders**: the map has none.
