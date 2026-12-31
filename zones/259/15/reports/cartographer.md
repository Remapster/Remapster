# Report: 259/15, r0 of the regeneration run

- Remark east-stairs-shut (Bev), done: the east corridor ends in a built wall at x 1196, y 1208 to 1224. Its two walls and the end are one line, `wall-t3e148`; `wall-t6d6fd` went into it. `floor-4`, the fading piece up to x 1228, is gone. The handoff east-stairs is replaced by east-end-closed, which asks the decorator for no stairs, name or arrow there.
- `floor-900`, changed on master, is kept as it was: the way on to map 1 in the west, with `data-covered="yes"`.

Nothing else in the drawing changed. There were no open findings.

## Checked
- The walkable floor ends at x 1196, where the wall now stands. The game map has a line across at the same place, once its offset of about 32 px is taken off.
- lint, reach, doors and drops are clear; reach names only the place the handoff no-exit says is meant.

## Moved or left out on purpose, as before
- Wall lines straightened by 1 to 3 px, and the gate grooves (4 px) taken out.
- The four stone pillars, the wall buttresses, the timber frames and the crops are left out; the game map draws none of the first three.
- The gap of about 7 yalm between the west deck and map 1's deck is not drawn: it is the open gate.

## Unsure
- East stairs: the 3D view shows an open flight with nothing across it, and the game map draws a piece past the line. That nobody can go up rests on the test in the game that the remark reports, and on the end of the walkable floor.
- Planting beds: by W-12 they could be pits. No mark is set, because the game map shows them green.
- Pillars: they are 5 yalm wide, so somebody may want them drawn.
