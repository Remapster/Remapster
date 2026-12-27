# Halvung, map 62/3: surveyor, round r0

## The trim

One trim, `halls`. No walkable way lies over another one, so one picture is enough.

- `cut` at 3 yalm over the floor: takes the cave roofs away.
- `notfloor` on the lava sheets (mesh `mag_camid`): flat squares under the cave ground that run on past the walls. The data counts them as floor (8471 square map units). They stay in the picture.

The cover passes: 98.11 % of the trim's target and of all floor. The limit is 98 %.

I tried removing the lava sheets as well. That took away the stray straight wall lines (62 lines became 40), but the cover fell to 92.5 %, so I did not keep it.

## Floor no picture shows

One place that is not marked as lava: 69 square map units under the rock bridge between the twin pools (px 992, 1216). It is an unseen flat floor over the lava, not a way.

## Remarks and findings

None in this round.

## Unsure

- **The lava as "not floor".** The style guide does not name lava. I went by the game map, which paints the lake gold, and by the sheets running on under solid rock.
- **The lava pools in the halls.** The data has an unseen floor over them, so people can probably walk there. The game map does not draw the pools. Whether to show them is open.
- **The two parts behind doors**, north (px 1344, 576) and south (px 800, 1568). The game map leaves them out. The data has them as floor, so they are shown.
- **The margin of the cover is thin** (0.11 points). Most of what is hidden lies at the banks of the pools.
