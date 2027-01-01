# Report, map 193/15, round r0 (regeneration ticket)

## ticket-2026-12-31: done

Each of the four rock columns has a closed outline with bare paper inside, and the floor has an opening there. The shapes follow the height map.

| cell | column | id | size (px) | nearest wall or ledge line (px) |
|---|---|---|---|---|
| G-8 | (854, 992) | wall-16 | 13 by 11 | 7.8 |
| H-8 | (1065, 1056) | wall-17 | 13 by 11 | 8.1 |
| F-11 | (800, 1367) | wall-18 | 13 by 13 | 6.4 |
| I-11 | (1119, 1367) | wall-19 | 13 by 13 | 5.5 |

None is joined to the wall. The height map has gently rising floor about 3 to 4 yalm wide behind each, the 3D views show the way open, and the data crosses it with no unseen wall. I did not try it in the game.

The 15 columns drawn before, the walls and the ledges are as they were.

## Also changed

- The handoff on the west tunnel said it was not proven that people can walk through. It now gives the result of the test in the game (F001, accepted): both ways are open. The drawing there is unchanged.

## Unsure

- **Ten more free columns have no outline.** They are 8 to 10 px across, at the limit of about 10 px in W-08, yet larger than some that are drawn: (843, 973), (1077, 1075), (825, 1290), (1096, 1290), (811, 1326), (1109, 1326), (818, 1355), (1102, 1355), (875, 1361), (1067, 1361). The ticket does not name them, so I left them. An editor may want them outlined too.

## Checks

`svgq.py finish`: lint, reach and doors are clean. It still lists 20 drops without a line, the tallest 1.3 yalm. I changed nothing there this round and did not look at each.
