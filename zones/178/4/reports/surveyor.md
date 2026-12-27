# The Shrine of Ru'Avitau, map 178/4: survey, r0

## Trims

- **halls**: the main storey at height 0, with the oval and round halls, corridors and side chambers. Everything over 2 yalms is cut: ceilings, door lintels and leaning wall ribs.
- **basins**: the basins 6 to 10 yalms under the floor of the four oval halls. The main storey is cut away, and so are the ribs and the underside of the hall floor that hid their edge.

Not counted as floor: the tops of door frames and wall ribs (3 yalms and more up), and the ribs that run round the oval halls and through the basins.

The cover passes, with both trims at 100% of their target.

## Floor no picture shows

- The floor at height 0 in the four oval halls. The data has it, but no picture of it, so no trim can show it. The halls trim targets it and shows the basin below in its place (handoff `oval-floor-nw`, `-w`, `-e`, `-se`).
- Strips on the ribs in the basins, marked as not floor.

## Wall lines

Corridors, round halls and side chambers come out clean. The oval halls have hardly any outline in the halls trim. Another cut height, leaving out the basins, and other `cliff_drop_yalm` and `reach_yalm` values did not help, so the defaults stay (handoff `oval-outline-nw` and the like).

## Game map

The trims remove no shape the game map draws. It does not draw the basins.

## Unsure

- Whether players ever get down into the basins. The data counts them as reached, but I saw no way down; the game map shows only the hall. If they are out of reach, they should step back or be left out.
- What the floor at height 0 looks like in the game. It may be a moving or see-through floor.

There were no remarks and no findings for this round.
