# Review r0 of map 276/1, Ra'Kaznar Inner Court

All 98 cells looked at. Two findings: one for `data` (high), one for the cartographer (low).

## For the editors

- **The large east hall is missing.** The game map draws a platform at (1364, 888), a corridor and a large square hall on this map. The data gives them to 276/0. Should the division of the zone be corrected? The roles cannot do it.

## What I am unsure of

- **Six platforms with a stepped centre**, at (468, 440), (1364, 440), (1620, 504), (724, 1336), (1556, 1336) and (1428, 1016). The walkable data has level floor across all six, so I take them as plain floor and not as holes (W-11). The data does not say whether they are lifts or teleporters; if they are lifts, they need the label "Elevator" (E-10).
- **The T-shaped ends** at (447, 760), (404, 1165), (596, 1357) and (1450, 1144) are closed, as on the game map. I looked at the first in 3D: an archway with no floor behind it. The other three I judged by their like shape. The data lists no exit there.
- **The west way** at (1140, 888) fades out into the thin square. A zone marker lies there, but no exit is listed, so it has no name.
- **The passages to 276/0** in the brief lie far below this floor. I agree with the cartographer that the maps only cross there.

## What the checks print

- `doors` flags all four doors. Their boxes are wider than the corridors; the flagged walls are the corridor's sides, and the ways are open.
- `reach` flags (595, 782) and (1427, 654). Both lie on the narrow rim 1 px outside a wall; nothing is cut off.
