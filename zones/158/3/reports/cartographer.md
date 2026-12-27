# Cartographer, map 158/3, round r0

No remarks and no findings to answer. The map is drawn new: the hall with its round bays, the two west chambers with their corridors, the north-east stair and the south-east stair chamber.

**Moved on purpose**
- The traced wall runs in and out round every pilaster. It is drawn as plain arcs on the outer edge of the walkable floor, about 3 px outside the trace, as on the game map (W-07).
- The two west corridors are mirror images of each other, with their small jogs ruled straight.

**Left out on purpose**
- The blank square in the hall, its four small squares and the straight edges at x 1216: they are only where the data was divided.
- The line the game map draws across the top of the north-east stair (y 832): it is the first step, and people walk over it.
- The edge of the warp platform in the south-west chamber: it is left to the decorator as a landmark.

**Left in the checks**
- `lint` names the west end of the stair parapet at 1158,832. It ends in the open there, as in the data.
- `drops` names the warp platform, pilasters and corridor corners, and pieces of chamber wall seen past the missing steps.

**Unsure**
- The south-east chamber is not on the game map, and no way from the hall reaches it here. It is drawn with full lines, as its stair leads on to 158/2. The reviewer may prefer it on 158/2 only.
- The two round wells are marked as holes, because floor of 158/2 lies at the bottom. A parapet about 1.5 yalm high stands round them, so people may not be able to drop in. The game map shows them plain.
- The way on in both stairs is set to `data-covered="no"`: with dashed sides, compose broke the rim of the wells.
