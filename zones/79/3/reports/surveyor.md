# Surveyor's report, map 79/3 (Caedarva Mire, Sharug Isle), r0

## Trim

One trim, `isle`. The map has one level, no rooms, and no floor over other floor that needs a second trim.

- One `drop`, of every object whose name starts with `_`. They are all plants: trees, bushes on the banks, grass, mushrooms. The ground under them is whole.
- The cover passed even with nothing removed (99.0%), because the crowns are full of gaps. I removed the plants so that the ground can be read. Now 99.98% of the target shows, and no floor patch of 20 square map units or more is missing.
- The rock in the north square stays.
- Tracing stays at its defaults. I tried `waist_yalm` 0.5, `cliff_drop_yalm` 0.5, `reach_yalm` 4 and `shortest_line_yalm` 14: the first three changed next to nothing, the last only took lines away.

## Remarks and findings

None in this round.

## Unsure

- The walkable floor ends in straight squares on open ground. The game map draws uneven edges a little inside them. The data does not show what stops people there.
- The high ground west of the pond, up to 36 yalms, counts as walkable in the data; the game map leaves most of it out. I kept it as floor.
- The pond has no water surface in the 3D data. The brief lists it as water but calls the game map's shape there "a filled shape".
- The game map draws the whole isle with its coast, and Dvucca Isle. This map's 3D data has only the ground round the two squares, and no coast.
