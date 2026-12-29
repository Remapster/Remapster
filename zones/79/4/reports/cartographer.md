# Caedarva Mire, map 79/4, round r0

There were no remarks and no findings.

## Drawn
- The hollow of Hediva Isle with its inner hill, the tunnel to Alzadaal Undersea Ruins, and the coasts of both isles.
- The walls follow the banks in the height map. The traced lines are short pieces here, so the walls are redrawn as whole lines with ids of their own.
- Eleven pieces of low ledge inside the floor, 1.1 to 2.5 yalm. Their gaps were measured in the heights.
- Two basins the game map leaves out, in the north and in the east, as the data has floor there.

## Moved or left out on purpose
- The steps of the data's grid are not drawn. Where a bank stands near, floor and wall go to the bank, up to about 20 px past the data's floor (south-west part of the north basin, east side of the east basin).
- Hilltop floor outside the banks is left out, and so is the piece in the south over the tunnel.
- The outer wall of the south-east shelf stands on nearly flat ground, after the game map.

## Unsure
- Whether players get to the two extra basins. The heights allow it; the game map shows hills.
- The east basin ends open in two straight edges, by E-01 and F-04. A wall there would look tidier, but the data shows none.
- The coasts are read from a game map of 512 px, so they are good to about 4 px. The faint inlets at the west edge are the least certain.

## Reports
- `reach` is clean. `lint` lists open line ends: the ledges' gaps, the coast at the map's frame, and faint inlets.
- `doors`: _27a is a small box standing free in the north basin, with no wall to open. _274 and _275 lie in the floor, outside this map's floor.
- `drops`: not each looked at. The tallest are trees and the pond's bank.

# Round r1

- F001: fixed. The shore (wall-15) runs round both sides of the inlet's prong.
- F002: fixed. The islet (wall-17) is marked as unreached, so its line is paler.
- Only these two lines changed.
