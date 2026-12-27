# Surveyor, 270/2 Cirdas Caverns, r4

The cover gate passes: 98.19% (goal 98%). In r0 to r3 it could not, since the data had no reached floor. The new data has.

## Trims

One trim, `caverns`, since no walkable floor lies over another. Two operations:

- Cut at the fixed height -25.2: the rock ceiling. The cave floor lies at -31.3 to -26.3.
- Drop `root_pla4_6`: 21 thick roots on the tunnel walls that hang over the edge of the floor.

| tried | visible |
|---|---|
| cut at -25, the trim of r0 to r3 | 97.67% |
| cut at -25.2 | 97.94% |
| cut at -25, those roots dropped | 97.97% |
| **cut at -25.2, those roots dropped** | **98.19%** |
| cut at -25, all roots dropped | 96.74% (root tops count as floor) |
| `above` 3 over the floor | 91.15% (follows shelves and root tops) |

What is missing is thin rims along the walls. "Floor no picture shows" is empty. The wall lines are 5 long lines, 4374 px, round the whole cave; no tracing setting was needed.

## Not done on purpose

`notfloor` on the roots, or on everything above -26, passes too (98.6% to 98.8%), but takes about 720 of 4223 square map units out of the count, and the second breaks the wall lines into 19. All floor of the data is still counted.

## Remarks and findings

None.

## Unsure

- The path search is now off for this map, so root tops and wall shelves count as floor and make levels 1 and 2. I looked at some of them, not at all 107 pieces. See `upper-levels-no-floor` in the handoff.
- The margin over the gate is small (0.19 points).
- The game map has no measured shift; its shapes agree by eye.
