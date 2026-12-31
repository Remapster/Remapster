# Batallia Downs [S], round r0 of the regeneration run

I went on from the last drawing. Three lines changed, all in the ledge round the north-west plateau. No finding was open.

## Remarks
- **plateau-ledge-drops**: done. The three gaps are closed through the points in the remark: at (816,660) by `ledge-t15332`, at (786,724) by `ledge-t35a21` and at (749,753) by `ledge-t40f9c`. Both ends on the rock were closed in the last run and stay.
  - Each line ends on the end point of the ruin's wall beside it, so that they join: (817,655), (787,718) and (754,755). That is 1 to 4 px past the last point in the remark. The walls themselves did not move.
  - The four paved ramps at (820,642), (788,706), (766,756) and (706,788) stay open. The remark says "no gap from rock wall to rock wall", but it lists no points at the ramps, and they are the ways up.
- **burrows-taken-out**: done before this run. The covered ways and the arches are still out of the drawing; I changed nothing there.

## Handoff
- `ledge-ramps` is rewritten. `plateau-drops` is new: it tells the decorator that the three places are drops, down only, and may need red arrows (E-09).
- `plateau-gaps-ask` is gone: the try in the game answered it.

## Checks
- `reach`: every exit is reached but z2c8 on the island, as in the original. The J-7 square and one piece of wall walk are meant.
- `lint`: 32 loose ends, 6 fewer than before; the six were at the three gaps. The rest are the same as in the last run.
- `doors`: it reports "no line" for all 18 doors, the same as in the last run. No line near a door changed.
- `drops`: 48 places beside walked floor have no line, as many as in the last run. I did not look at each one.
- `diff --traced` was not run: this folder has no `walls.svg`.

## Unsure
- **The ramps**: I read the remark as closing only the gaps beside them. If the ledge is meant to cross the paving too, that needs another word from an editor.
- **The join at (787,718)**: the ledge makes a small step of 4 px to meet the wall's end.
- **The Jeuno road** (from the last run): the walkable floor stops at x 1504 with nothing visible in the way. It may be the edge of the data and no real barrier.
- **F003** (short walls that end square) is compose's. Square ends still show in the preview, at the ramps' walls for instance.
