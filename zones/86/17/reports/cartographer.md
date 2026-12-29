# Everbloom Hollow, 86/17: cartographer, round r0

There were no remarks and no findings.

## Drawn
- The whole cave as one natural floor on level 0, with natural walls. All 13 traced lines are used, each moved or cut a little.
- Eight passages, open, each with 36 px of floor beyond. The six doors are open.

## Changed or left out on purpose
- Three wet hollows, near (1176, 1044), (920, 1064) and (856, 1112): the traced lines broke off or crossed the way. The walls are joined past them and the floor runs on, as on the game map.
- The missing walls at (832, 1128) to (848, 1120) and (916, 1068) to (924, 1104) are drawn by hand along the floor's edge.
- The wall is open at the north-west basin and the north-east pond, as on the game map. The floor stops at the water.
- The cave behind doors _kej and _kek is open cave, not a room: the game map draws it so and people walk through it.
- Left out: holes high in the walls, rock shelves, the low bench, the boulder, and the rock steps on the two slopes, which people walk over.

## Checks
- `reach` and `doors` are OK.
- `lint` names four loose ends: the wall ends at the basin and the pond, meant.
- `drops` lists 34 beside walked floor without a line, the tallest 1.9 yalm. By their positions they are the sill at door _ken, the rock steps and rock at the foot of the walls; I did not look at each one in 3D.

## Unsure
- The basin's bed is about 10 yalms down. If the decorator draws no water there, its edge needs a ledge.
- The three hollows could be shallow water. No surface was found.
- The height tone hardly shows, though the floor runs from about -20 to 1 yalm. I left mapgen's own heights, so that the zone's maps stay alike.
