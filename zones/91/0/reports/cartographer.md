# Rolanberry Fields [S], map 91/0: cartographer, r0

The drawing of the last run goes on, with only the changes below.

## Remarks

- **ticket-2026-12-31**, the gates: it holds for nine of the eleven doors. I looked at those nine in mg view from both sides.
  - `_2j0`, `_2j1`, `_2j2`, `_2j3` and `_2j4` have two wooden leaves, shut.
  - `_2j5`, `_2j6`, `_2j7` and `_2j8` have a grille down to the ground, from side to side.
  - `_2j9` and `_2ja` are the doors of the two exits to Crawlers' Nest [S]. They get no mark.
  - **The marks are not in this drawing.** R-03 puts them on `decorations`, which is the decorator's layer. The handoff `shut-gates` has the two shapes for each gate. I tried them once in the preview, where they fitted, and took them out again.
  - The walls had to change at two gates, so that they run on past the mark. `_2j6` has its two towers now, as the other gates of its kind do (`wall-910`, `wall-911`; `wall-6` is shorter and `wall-7` is gone). `_2j0` has a short pier on each side (`wall-912`, `wall-913`).
- **ticket-2026-12-31**, the field wall: done, see F015.
- **partings-ledge-closed**, **ledges-to-the-cliff**, **crystal-chain-walls**: done in the last run and not touched.

## Findings

- F015: `wall-tdc0eb` has its full length, from (1033, 1592) to (1043, 1577).
- F002, F004 and F005 stay fixed; nothing near them changed.

## Kept from earlier runs

- The ids of the crystal ridges are `wall-905` to `wall-908`, as compose refuses `chain-wall-1` and the like.
- The ponds are holes in the floor with no line, for the decorator.
- The coast comes from the game map, as the data has no sea. That map is only 512 px wide, so the coast may be a few px off.
- Market Bridge is on the game map only. The bridge to Sauromugue Champaign follows the angle of the data.
- No room is drawn: the floor behind door `_2j1` is the hollow inside of the fort wall.

## Unsure

- **How the nine gates open.** The data I have does not say. I took them as opened by examining, so the marks are plain. An editor who knows better should say so (handoff `shut-gates-open-how`).
- **The mark of `_2j1`** lies under the walk on top of the fort wall. I would still show it, as it is the gate of the fort.
- **The north tip of the ridge in K-10** (`wall-908`) is still open: a strip of grass about 3 yalms wide seems to lead round it. Nobody has tried it in the game that I know of.
- **ledge-4 as a drop.** By the data people can drop from the basin to the fields but not come back. This is not tested in the game.
- `svgq.py doors` still says "no line" for nine doors. Seven are gates between towers or wall ends, and two are the exits to Crawlers' Nest [S].
- `measure.py drops` still lists 49 short drops with no line. I did not look at each one again.
