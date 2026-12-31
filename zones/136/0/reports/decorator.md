# Decorator, map 136/0, r0 of the regeneration for the tower stencil

There were no findings. One remark was new.

## The remark glacier-tower-stencil: done

- Each of the six towers is now the stencil `tower-beaucedine`, 33 by 38 px, upright, not turned and not mirrored, with the middle of its foot exactly at the place the remark gives.
- The thirty feet round the old rooms (tower-1-foot-1 to tower-6-foot-5) are gone.
- No tower had to be moved. The free space between the ink of a tower and the nearest wall or ledge, measured on the shapes:

| tower | foot at (px) | free space (px) |
|---|---|---|
| northwest (F-7) | (752, 930) | 5.2 |
| north (I-7) | (1106, 931) | 4.2 |
| middle (H-8) | (1008, 1087) | 6.4 |
| east (J-8) | (1232, 1055) | 7.8 |
| southwest (G-9) | (880, 1219) | 3.5 |
| south (H-10) | (1072, 1309) | 7.5 |

- No name, arrow or other symbol stands near the sides where people walk in. The nearest symbol to any tower is a gate post, 30 px from the south tower.
- The drawing has no areas tower-1 to tower-6 any more, so their groups are gone from `decor.svg` and the towers stand in the group snowfields.
- The other black structures, the gates, the black fort, the sea and all labels are unchanged. The pits and shafts are the cartographer's and were not touched.

## On the map

- **Water**: the Sea of Shu'Meyo, along the drawn coast and out to the edge of the map.
- **Landmarks**: six stone towers, four round and five squat black structures, two gates, the front of the black fort.
- **Labels**: Xarcabard [S], Batallia Downs [S], Sea of Shu'Meyo. The game map prints no other names.

## What the checks still list

- `decor-check`: the four gate posts and the black fort lie on walls. That is meant.
- `labels`: two grid lines touch the text box of the sea's name. Its place is the given one.

## Unsure

- The door in the stencil looks south. At the southwest, east and south towers people enter from another side. The remark asks for no turning or mirroring, so it stays so.
- From earlier runs, not looked at again: the nine deep cliff drops have no arrow, as an unseen wall runs along each rim (handoff cliff-drops). Only a try in the game would settle it. That people can fall through the three holes is likely, not proved.
- The black structures are not on the game map. The remark keeps them.
- North and south of the drawn coast nothing shows where the shore runs. The edge of the water there is a guess.
