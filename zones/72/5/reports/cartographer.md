# Report, 72/5, round r1

## This round
- F004, fixed: the six columns in the low courts are drawn. Those in the north and south halls are 2 px off their traced place, to stay clear of the ledge.
- Nothing else changed. The rest of this report is from r0 and still holds.

## Drawn
- 17 chambers, their corridors and the three halls: one floor on level 0, straight built walls. All of it is laid stone.
- The sizes come from the traced lines and the height map. The pieces repeat on a 64 px grid and mirror about y 1088, so `scratch/draw.py` writes them from that grid.
- The drop of about 4.5 yalms in each hall is a ledge with its round bay.

## Moved or left out on purpose
- The traced lines were broken up by wall ornament and false doors. They are joined into long lines, so most lines have new ids instead of the traced ones.
- The end walls of a chamber and its corridor, 4 to 6 px apart, are one wall with the doorway in it.
- Left out: the other columns and pillars, low platforms, false doors, the strip outside the great windows, the sea floor.

## Checks
- `lint` finds nothing. `reach`, `doors` and `drops` still report items; the handoff explains them.
- The three tone heights are left as mapgen sets them. The floor spans about 13 yalms, so the chambers show almost one tone.

## Unsure of
- Whether the two platforms in the east hall are lifts, and so whether its ledge should show a way up.
- Whether the closed door at the west end of the west stair, at (1122, 1088), leads anywhere. The data has no floor behind it.
- Whether the nine columns of the same size on the upper floor, eight in the north and south halls and one at (960, 896), should be drawn as well. F004 does not name them.
