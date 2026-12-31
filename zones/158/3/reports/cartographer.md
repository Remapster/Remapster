# Cartographer, map 158/3, round r0 (regeneration, #756)

**F005, fixed.** The round wells of the north-east and the south-east stair (`wall-2`, `wall-3`) are now pits, `data-pit="1"` in place of `data-hole="1"` (W-12). Their outlines are as they were, and the preview fills both brown. Nothing else in the drawing changed.

**Corrected.** The last report gave the rim round the wells as about 1.5 yalm high. That holds only near its four posts, at about 1.6 yalm. Between them it dips to about 0.8 to 0.9 yalm over the floor, under the climb of 1 yalm.

**Not mine.** The name of the teleport to Stellar Fulcrum (N-02, F006) is the decorator's.

**As before, on purpose**
- The walls are plain arcs on the outer edge of the walkable floor, without the pilasters (W-07). The two west corridors mirror each other.
- The blank square in the hall, its four small squares and the straight edges at x 1216 are only where the data was divided.
- The line of the game map across the top of the north-east stair (y 832) is the first step, so no wall is drawn.
- The edge of the warp platform is left to the decorator as a landmark.

**Left in the checks**
- `lint` names the west end of the stair parapet at 1158,832. It ends in the open there, as in the data.
- `drops` names the warp platform and two pieces of chamber wall seen past the missing steps.
- `reach` and `doors` are OK.

**Unsure**
- Whether people can get over the low parts of the rim and fall in. The wells are pits because W-12 names the well at 158/2 G-10 as its example, and its rim has the same shape and dips in 3D. Only a try in the game would settle it, for all these wells alike.
- The south-east chamber is not on the game map, and no way from the hall reaches it here. It keeps its full lines, as its stair leads on to 158/2.
