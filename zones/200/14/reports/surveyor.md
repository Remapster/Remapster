# Survey of 200/14, Garlaige Citadel, r0

**One trim, `chamber`.** The map is a rock corridor, an anteroom and a round chamber, all on one level near height 0.

- `cut` at height 3: takes away the ceilings, the vaults and the wall sill. A cut 3 yalm over the floor showed only 94.9%, because it followed the sill and the machine upwards. Of the fixed heights 2, 3, 3.4, 5 and 7, 3 showed the most floor.
- `notfloor` on the sill, 3.5 to 6 yalm up the walls: no stair or ramp leads there.
- `notfloor` on the machine in the middle: its sloping body counted as floor.
- Tracing `reach_yalm` 4 and `shortest_line_yalm` 4: 341 px of wall lines instead of 270, nearly all of the gain on the chamber's outline. Its west side is still missing.

**Cover:** passed, 99.5% of the target and of all floor. No patch of floor is missing from the picture. The two `notfloor` operations take 34 square map units out of the count; without them the cover would be measured on 229 instead of 196.

**Remarks and findings:** none.

**Unsure**

- Whether the brick wall at the west end lets people through (`west-wall` in the handoff). The data has floor on both sides, the picture a solid wall.
- Whether the machine is to be drawn. The game map leaves it out.
