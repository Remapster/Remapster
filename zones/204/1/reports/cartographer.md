# Report of the cartographer, map 204/1 (Fei'Yin), r0

This run is for a regeneration ticket. It had one remark for me, rubble-ledges, and no findings. The rest of the drawing is as it was.

## The remark

rubble-ledges: done. Three ledge lines, each from wall to wall, where the height map has the edge of the rubble. Walls and floor are unchanged, and no stones are drawn.

| cell | line | place | high side | rubble top to floor (yalm) |
|---|---|---|---|---|
| E-8 | ledge-46 | y 1083, x 665 to 679 | north | about 17.2 to 16 |
| H-7 | ledge-47 | x 979, y 857 to 871 | west | about 17.2 to 16 |
| H-6 | ledge-48 | x 1043, y 729 to 743 | west | about 17.2 to 16 |

Right at the foot of the rubble the ground lies at about 15.5, which gives the 1.5 yalms and more of the remark. The line in H-7 stands at x 979, not 980: the edge is there, and so is the corner of the south wall. The ends in H-7 and H-6 are those of the drawn walls, up to 2 px beyond the remark's numbers.

The decorator is told where the three one-way arrows go. I looked over the texture of the whole map: no other corridor has rubble across it.

## Left out on purpose

- Wall teeth, ledges on the walls, posts, fallen pillars, small rubble and niches in the walls.
- The wider floor of the ramps (up to 2 px a side) and the flared ends of the basins.
- No floor on level 1: those pieces are ledges, and the stairs are drawn on the main floor.
- The data past the southern zone line from y 1467 on, and the round room past the exit at (1416, 992).

## Unsure

- The broken stairs in the two eastern stair rooms, at (1350, 832) and (1350, 1152). A step is missing there: about 1.5 yalms up in the south and middle, about 0.9 on the north side. stops.geojson calls it a drop with no way back. I drew no ledge, as two exits lie behind these stairs. Somebody should try in the game whether people get up.
- The preview shows no visible shadow at the foot of the three new ledges. The lines stand where the drop is; the rubble is small.
- The eighth basin, at (780-811, 844-875): in the data, not on the game map. It is drawn.
- The west end at (922, 736): closed on the game map, a passage to 204/14 in the brief. It is drawn open.
- Heights: the halls lie at 16 and 24 yalms, and with the standard tone they look alike. I set nothing.

## Checks

All 4 exits are reachable, all 3 passages have floor and all 15 doors are open. reach counts a ledge as shut both ways, and still finds no part cut off: every place has another way round. Lint names four stubs, which are the sides of the two stair room doors. The drops still listed are the fountain, the two broken stairs, wall feet, fallen pillars, posts and the part past the southern exit.
