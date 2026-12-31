# Cartographer, map 42/2, round r0

There was no feedback, and one finding, F001.

## Changed

- F001, fixed: the four cave tunnels (G-5, H-6, I-5, I-6) now end at the unseen walls that stop people coming from the cave. Each has a natural wall there, joined to the tunnel's sides. The floor and walls behind are taken out (E-01, E-11). The last run had drawn the tunnels to their dark ends.

## Left as it was

- Everything else, with the changes from master, is as it was placed. `svgq finish` names nothing in the four tunnels; the 5 reach places and 14 drops it lists are on the approved original too.

## Unsure

- `reachable.geojson` counts the four tunnels as reached, against the unseen walls in `stops.geojson`. The walls span the level floor, and only the foot of the rock lies past their ends, so I went by the walls. Nobody has tried it in the game for this map.
- The low way under the west walkway (F-9) still fades out to the west at x 718. The data's floor ends near x 745, and the brief names no exit, passage or change there. It stays as on the original.
