# Pso'Xja, map 9/8

## Trim
One trim, `tower`, unchanged in this run. All the floor is one storey: the round hub, four halls with square rooms, and the hall and staircase up to Beaucedine Glacier. No floor lies over other floor.

## What is removed
- One cut, 3 yalms over the floor: ceilings and the dome.
- `notfloor` over the flat part of the map, above 2 yalms: the back of the dome, cornices, pillar tops and ceiling edges, which the data counts as floor.
- Seven `notfloor` boxes, stepped up the staircase: the same cornices 4 yalms over the steps. One box cannot do it, since the steps at the top are higher than the cornice at the foot.

Cover: 100%. The one patch no picture shows is the back of the dome. Tracing: defaults.

## The ticket
"Bring it to the style guide of today: walls, floors, exits, holes and pits, labels."
- The trim fits the style guide as it is, so the ground under the other roles does not move.
- Holes and pits: the map has none in its data.
- Exits: the picture shows the staircase past the zone line, as far as the data goes. How far it is drawn is the cartographer's.
- Stairs: the flights and landings are now in the handoff, for the decorator.
- Walls and labels: nothing in my files.

## New: the loops can be measured
The last run said the three corridor loops and long rooms of the game's map have no geometry. That holds for this place only. Another copy of the tower in the zone, with its hub at (352, 128) in map units, has all three, with the same hub and halls, and they lie on those of the game's map. Their measures are in the handoff (`loops-measured`). I did not add them to the trim: they belong to another map's geometry.

## Notes and findings
None for this role this round.

## Unsure of
- In that copy the far leg of each loop also has a narrow doorway. The feedback `narrow-doorways` leaves the loops as they are because they had no measured geometry. Whether the three far doorways should now be narrow too is for the editors.
- The staircase goes on past the zone line. Whether people walk that last bend is not known.
- The staircase walls have almost no wall lines. Four other tracing settings changed nothing; the measures are in the handoff.
