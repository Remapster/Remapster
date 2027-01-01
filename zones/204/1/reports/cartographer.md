# Report of the cartographer, map 204/1 (Fei'Yin), r0

This run is for a regeneration ticket. The new remark for me is broken-stairs-ledges; there were no findings. Two lines are new, the rest of the drawing is as it was.

## The remarks

broken-stairs-ledges: done. One ledge line across each broken stair, from side line to side line. The sides, doors, corridors and floor are unchanged, and no rubble is drawn.

| cell | line | place | high side | fall (yalm) |
|---|---|---|---|---|
| K-7 | ledge-49 | x 1350, y 826 to 838 | east | about 1.9 (stops.geojson) |
| K-9 | ledge-50 | x 1350, y 1146 to 1158 | east | about 1.9 (stops.geojson) |

The height map has the edge at x 1349 to 1351, so the line stands on it. This settles the question broken-stairs of the last run, and that entry is gone from the handoff. The decorator is told where the two one-way arrows to the west go.

rubble-ledges: done in the last run and still there: ledge-46 in E-8, ledge-47 in H-7 (at x 979, where the edge and the wall's corner are) and ledge-48 in H-6.

## Left out on purpose

- Wall teeth, ledges on the walls, posts, fallen pillars, small rubble and niches in the walls.
- The wider floor of the ramps (up to 2 px a side) and the flared ends of the basins.
- No floor on level 1: those pieces are ledges, and the stairs are drawn on the main floor.
- The data past the southern zone line from y 1467 on, and the round room past the exit at (1416, 992).

## Unsure

- The exits to Cloister of Frost (1417, 832) and to Qu'Bia Arena (1448, 1200) can now only be walked into from outside: nobody gets to them from the halls. That follows from the remark. Whether their labels should say so is for the decorator and the editors.
- The eighth basin, at (780-811, 844-875): in the data, not on the game map. It is drawn.
- The west end at (922, 736): closed on the game map, a passage to 204/14 in the brief. It is drawn open.
- Heights: the halls lie at 16 and 24 yalms, and with the standard tone they look alike. I set nothing.

## Checks

All 15 doors are open and all 3 passages have floor. Two of the 4 exits are reachable from each other; the other two are the ones behind the broken stairs, marked as meant in the handoff. Lint names four stubs, which are the sides of the two stair room doors. The drops still listed are the fountain, the top of the two stairs at x 1363 (trim L0 leaves out the upper steps there, so it is no drop), wall feet, fallen pillars, posts and the part past the southern exit.
