# Batallia Downs [S], round r0 of the regeneration run

I went on from the last drawing. Three lines changed; no finding was open.

## Remarks
- **burrows-taken-out**: done on master already. The covered ways, their dashed lines and the fifteen arches are gone, and the floor runs on there. I checked it and changed nothing. The old handoff on the burrows was wrong now; the new one, `burrows-gone`, gives the place of each of the fifteen mouths, for the hills and their entrances.
- **plateau-ledge-ramps**: both ends of the ledge are closed: in the west (`ledge-20`) and in the north (`ledge-t47c7f`). They end on the rock line itself, at (660,789) and (821,596), about 1 px from the points in the remark. The heights show a sharp drop at both. All other gaps stay.

## Also changed
- **Ramp at (706,788)**: its inner side had no line along the paving, though the ground drops 2.7 yalms there. `wall-109` now runs on to (717,787), as at the other three ramps.

## The ticket
- **Map numbers beside the exit names (#92)** and **entrance signs (#910)**: names and signs are the decorator's. I moved no wall for them. My preview shows the exit names at their first places, so it says nothing about how they stand in the end.

## Checks
- `reach`: every exit is reached but z2c8 on the island, as in the original. The J-7 square and one piece of wall walk are meant.
- `doors`: each of the 18 doors has an opening at least as wide as the door.
- `lint`: 38 loose ends, at ramps, gates, ledges and free walls. I did not go through each one.
- `drops`: 48 places beside walked floor have no line. I looked at the ones at the fort ramps in K-8 and K-9: the drop between the two flights of a ramp is too small to draw. Many of the others are the mouths in the mounds, where the hills go. I did not look at each of the rest.
- `diff --traced` did not run: this folder has no `walls.svg`.

## Unsure
- **Three short gaps beside the ramps**, at about (816,660), (786,724) and (749,753). No paving leads up there and the picture shows some rock. The ground falls 4 to 5 yalms over 6 to 8 yalms, close to the steepest slope people can climb. The remark keeps this map's gaps, so I left them open. A try in the game would settle it (handoff `plateau-gaps-ask`).
- **The Jeuno road**: the walkable floor stops at x 1504 with nothing visible in the way. It may be the edge of the data and no real barrier.
- **F003** (short walls that end square) is compose's. The preview still shows square ends at some of the ramps' lines.
