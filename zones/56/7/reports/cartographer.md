# Periqia, map 56/7

## Round r2

- **F003**, fixed: door `_jk7` at (754, 1248) has a short built wall from each side of the tunnel (`wall-45`, `wall-46`), with about 7 px clear between them. The tunnel's walls and floor beside it have their own width again.

## Round r1

- **F001**, fixed: the edge beside the stairs of the south loft (`ledge-19`) ended 6 px from the wall, and compose closed that gap. It now ends 9 px away, and the way from the stairs onto the loft is open in the preview. Nothing else changed in that round.

The rest of this report is about the first drawing, round r0, and still holds. There were no remarks.

## What is drawn

- **Outline.** Taken from the walkable floor and simplified to 1.8 px. 95 % of the length of the traced lines has a drawn line within 3 px. All ground is rock, so floor and walls are natural; only the rope bridge and the two lofts are planks. The walls have ids of their own, not the traced ones, because one wall here follows several traced lines.
- **West cave.** The two ledges, the ravine, the pools and the rope bridge are drawn by hand from the heights. The bridge is one piece from ledge to ledge, also where the walkable data has a gap.
- **Passages.** All eight are open, with a short way past each. The ravine goes on west to map 56/6 on both banks.
- **Five round chambers.** Each has a short ledge where the ramp turns round a crag, a drop of 3 to 7 yalm. The game map leaves these out.

## Moved or left out on purpose

- The pillars in the tunnels, and the two large ones beside the pools, are closed outlines. The game map has none of them, but people walk round them.
- The edge of the south pool is moved by up to 3 px to meet its pillar.
- The gap of 5 px between the lofts of the store cave and the west wall is left out.
- Boulders, the barred storerooms under the lofts, and the steep slopes inside the caves have no line.
- The banks of the small pools have no line under the bridge, which is too narrow for one.

## What the checks still say

- `lint`: five loose ends. They are the ends of the five ramp ledges, and meant.
- `reach`: no floor at (760, 1148). That is the ravine's water. The low floor north-west of the ledges is joined under the bridge, and marked as meant.
- `doors`: `_1kq` is a box wider than its tunnel, which is open. `_jkj` lies in the bridge.
- `drops`: 235 with no line. I looked at the tallest 40 or so in the list, not at all of them: they are boulders, the feet of walls and pillars, planks in the water and the storerooms. The other 194 are 1.7 yalm or less.

## Unsure

- The gate of the store cave at (1144, 928) is drawn open, as the data has it. The game map has a wall there.
- `_1kq` at (1016, 1120) is a heap of rock across the whole tunnel in the 3D view, not a gate. It is drawn open, on the guess that people clear it.
- The lofts of the store cave are not on the game map. They may be more than it needs.
- The way past x 760 in the ravine follows a view from above and the game map, not measured heights; the two differ by some px there.
