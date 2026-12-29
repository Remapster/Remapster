# Report, review r1 of map 30/1

All 39 cells of this review looked at. F001 to F004 are fixed and there is no new finding.

## For the editors

- **F005, exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. Are they exits of this map, and where do they belong?

## Unsure, as in r0

- **Small islands.** The data has no walkable floor on them, and they are drawn with full lines. If players cannot get there, F-03 asks for paler lines.
- **West islet** (islet-west). It is only on the game map, which fills it as land. Here it has a pale outline and no floor (S-02, F-04).
- **North-east scrap** at (1508, 868), about 175 square yalms at the data's edge, is left out, as nothing leads to it.

## The tools' lists

- **lint**: 11 loose ends, all open ends in the north where the data stops.
- **reach**: 21 islands, all meant. The new one is the upper half of the north valley.
- **drops**: 128 beside walked floor, down from 177. No drawn floor reaches far over the edge any more: the largest patch outside the walkable data is about 40 square px.
