# Report, 72/5, regeneration run, round r0

## This round
- Remark upper-floor-columns and F005, done: the nine thick columns of the upper floor are drawn as small closed outlines, the size of those beside the balconies, with the floor taken out and no hole mark. Four stand in the north hall, four in the south hall, one in the chamber at (960, 896).
- The 3D view confirms them. The one at (960, 896) is thicker than the other columns of its chamber. The twin chamber at (960, 1280) has only a thinner one in that place, so nothing is drawn there.
- Nothing else in the drawing changed. The handoff now says that nobody can drop from the hall ledges (F001, F002), so they get no red arrow.
- `walls.svg` was not in the sandbox. The ids and places of the nine traced lines come from the list the last run kept (`mapgen-artifacts/diff.txt`), so their shapes are drawn new inside those bounds and not copied.

## Drawn (from the last run, still holds)
- 17 chambers, their corridors and the three halls: one floor on level 0, straight built walls. All of it is laid stone.
- The sizes come from the traced lines and the height map. The pieces repeat on a 64 px grid and mirror about y 1088.
- The drop of about 4.5 yalms in each hall is a ledge with its round bay.
- F004: the six columns in the low courts. Those in the north and south halls are 2 px off their traced place, to stay clear of the ledge.

## Moved or left out on purpose
- The traced lines were broken up by wall ornament and false doors. They are joined into long lines, so most lines have new ids instead of the traced ones.
- The end walls of a chamber and its corridor, 4 to 6 px apart, are one wall with the doorway in it.
- Left out: the thinner columns and pillars, low platforms, false doors, the strip outside the great windows, the sea floor.

## Unsure of
- Whether the two platforms in the east hall are lifts, and so whether its ledge should show a way up.
- Whether the closed door at the west end of the west stair, at (1122, 1088), leads anywhere. The data has no floor behind it.
- Whether the four columns of the east hall, at about (1261, 1069), (1298, 1069), (1261, 1106) and (1298, 1106), should be drawn. The column is thin (about 5 square yalms, estimated from the 3D view), but each stands in a ring of posts about 13 px wide. No remark names them, so they are left out.
