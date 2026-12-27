# Pso'Xja 9/6, surveyor, r0 of the regeneration

## Result
`trim.json` is unchanged. The ticket is about how the map is drawn, and both trims still show what the style guide asks for. What changed is `handoff.json`.

## Trims
- `halls`: the whole storey. Cut 2 yalms over the floor, the ceiling slabs over the pits dropped by name, the staircase of the east hall kept.
- `under-stairs`: the same storey without that staircase, because hall floor goes on under its landing and upper flight.

Cover: passed. halls 99.3%, under-stairs 99.4%, all floor 99.2%. "Floor no picture shows" lists one patch, 176 square map units in the lift shaft: there is no geometry there even untrimmed.

I looked at both trims, at the wall lines of both, and in 3D at the shaft, the four pits, the floor hole and the staircase.

## Handoff
- `lift-shaft` replaces `lift-disc`. The old note asked for a full round floor; finding F003 settled the shaft as open, with floor on the balcony only.
- `open-pits` and `floor-hole` now give each place and say that they are open to the map below.
- `trap-floor` is new: the door _i9x is a strip of plain floor.
- `under-stairs-trim` and `stepped-passages` now say which wall lines only `under-stairs` has, and that the line across the end of the north-west passage is no wall. `east-stairs` holds as before.

## Remarks and findings
No feedback, and no open finding for the surveyor.

## Unsure
- The lift. The data has a patch of floor at -16.8 in the shaft and the game map fills the circle, while F003 left it open. The style guide calls a lift a plain platform with the label "Elevator". The reviewer should decide.
- Wall lines are still missing along the stepped passages. Tried this time on `halls`: cliff_drop_yalm 2 (no change), city_shortest_line_yalm 2 (20 more lines, 17 more short pieces), city-wall-tracer alone (less line in all). I judged these by the printed counts, not by their pictures. None was saved. The earlier run tried reach_yalm, waist_yalm and gap_yalm without effect; I did not repeat those.
- The style guide pages in this folder do not include the one on walls, so I could not check the pits and the hole against its rules W-11 and W-12.
