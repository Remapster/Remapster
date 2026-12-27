# Report, 72/5, round r0

First drawing. No feedback and no findings to answer.

## Drawn
- 17 chambers, their corridors and the three halls: one floor on level 0, straight built walls. All of it is laid stone.
- The sizes come from the traced lines and the height map. The pieces repeat on a 64 px grid and mirror about y 1088, so `scratch/draw.py` writes them from that grid.
- The drop of about 4.5 yalms in each hall is a ledge with its round bay.

## Moved or left out on purpose
- The traced lines were broken up by wall ornament and false doors. They are joined into long lines, so most lines have new ids instead of the traced ones.
- The end walls of a chamber and its corridor, 4 to 6 px apart, are one wall with the doorway in it.
- Left out: pillars, low platforms, false doors, the strip outside the great windows, the sea floor.

## Checks
- `lint` finds nothing. `reach`, `doors` and `drops` still report items; the handoff explains them.
- The three tone heights are left as mapgen sets them. The floor spans about 13 yalms, so the chambers show almost one tone.

## Unsure of
- Whether the two platforms in the east hall are lifts, and so whether its ledge should show a way up.
- Whether the closed door at the west end of the west stair, at (1122, 1088), leads anywhere. The data has no floor behind it.
