# Report, map 193/15, round r0 (regeneration ticket)

## ten-free-columns and F003: done

Each of the ten rock columns has one closed outline with bare paper inside, and the floor has an opening there. The shapes follow the height map.

| cell | column | id | size (px) | nearest other line (px) |
|---|---|---|---|---|
| G-8 | (843, 973) | wall-23 | 11 by 9 | 15, wall-16 |
| H-8 | (1077, 1075) | wall-24 | 11 by 9 | 15, wall-17 |
| F-10 | (825, 1290) | wall-25 | 9 by 7 | 30, wall |
| I-10 | (1096, 1290) | wall-26 | 9 by 7 | 11, wall-1 |
| F-10 | (811, 1326) | wall-27 | 10 by 9 | 31, wall-18 |
| I-10 | (1109, 1326) | wall-28 | 10 by 9 | 31, wall-19 |
| F-11 | (818, 1355) | wall-29 | 9 by 11 | 14, wall-18 |
| I-11 | (1102, 1355) | wall-30 | 9 by 11 | 15, wall-19 |
| G-11 | (875, 1361) | wall-31 | 10 by 9 | 16, ledge |
| H-11 | (1067, 1361) | wall-32 | 10 by 9 | 16, ledge |

None is taken into a wall: the data has reached floor all round each, and no unseen wall near it. I did not try it in the game.

## Nothing to do

- **ticket-2026-12-31**: its four columns (wall-16 to wall-19) are drawn and unchanged, as are the 15 older ones.
- **strange-apparatus-room**: the chamber, the small hall and the tunnel are drawn as the remark describes. I looked at them in the preview and changed nothing. A new handoff entry says that they are meant.

## Left out on purpose

- **Thinner rocks in the halls.** They are about 6 px across and cover 31 square px at most, where the ten cover 54 to 71. That is under the size in W-08.
- **20 low drops** that the check lists, the tallest 1.3 yalm. All lie within about 5 px of a drawn wall, as a bank at its foot, and such a bank has no line of its own.

## Unsure

- Whether a red arrow touches wall-31 or wall-32: I do not see the decorator's drawing. The handoff asks the decorator to look.

## Checks

`svgq.py finish`: lint, reach and doors are clean; drops lists the 20 above.
