# Pso'Xja 9/10: survey notes

One layer, `halls`: the two north rooms and their corridors up to the warps. All of it lies at height 0 (down to -0.25), and none lies over other floor.

- `cut` 3 yalm over the floor: ceilings and upper walls.
- `notfloor` from 3 to 21 yalm: moulding, pillar and door-frame tops. Wall ornament, no way up.
- Three areas past the warps, each with a `scenery` op (takes its floor out of the count) and a `cut` at a fixed height under the floor (takes it out of the picture). A `drop` left ragged ends at the warps, since it takes whole triangles.

## Notes

- `north-rooms-only`: done. Cut lines in map units: y 232 for the passage south, x 284 for the two arms of the loop. The round hall, its arms, the south passage and room, and the loop's east end are gone.

Cover: 100% of the floor that is left. Wall preview: 11 lines, open at all three warps.
Findings: none this round.

## Unsure

- The note does not name the east end of the north-east loop. It lies past both east warps, so "up to the warps" takes it out. If it should stay, remove the ops with the box [284, 208, 304, 239].
