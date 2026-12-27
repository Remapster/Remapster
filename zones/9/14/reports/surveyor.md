# Survey of 9/14 (Pso'Xja), r0 of the regeneration

## Trims

One trim, `halls`, unchanged. I checked it against the style guide of today and found nothing to change: all floor shows, and nothing it takes away is floor by the guide.

- `cut` 3 yalm over the floor: ceilings and upper walls.
- `drop` bos_ten00: the great hall's ceiling, whose scraps stayed over the empty middle.
- `notfloor` from -28.9 to -15.9: tops of wall mouldings and backs of ceilings. It also takes a few of the highest blocks of the rubble heap.
- `exclude`: the ground under the solid warp platform. This is the one patch under "Floor no picture shows" (37.4 square map units).

The cover passes: 99.8% of the trim's target, 98.9% of all floor. The wall preview gives 54 lines with the default tracing.

## Changed: the handoff

- `hall-stairs` was wrong. The south balcony is not all near -32: two flights lead down inside this map to corner landings at -38. This matters for the height tone and the stairs. The trim's own description still says "near -32"; I left it, so that `trim.json` does not change for a text.
- `hall-stairs` and the new `corridor-end` name the lines the wall preview draws across open ends: y 259 at both landings, x 320 in the southeast corridor.
- `floor-holes`: the style guide gives holes no red arrow; the last drawing had eight.
- `laid-floor` is new: all floor is laid and all walls are built.
- `hall-middle` and `rubble` are more exact.

## The ticket

The new looks of walls, floors, exits, holes and labels are for the cartographer, the decorator and compose. For my files it meant the notes above.

## Remarks and findings

None for me.

## Unsure

- Whether players can pass the rubble in the southeast corridor. The floor data and the game's map both go on past it. If they cannot, the part behind it is unreached floor and its lines would be paler (F-03).
- The middle of the great hall belongs to 9/15 and is empty here, while the game's map draws the full square.
- The "unreached floor visible" figure in the cover (378.6) is, by the numbers, the visible part of what `notfloor` takes out.
