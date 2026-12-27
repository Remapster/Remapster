# Surveyor's report, Arrapago Reef 54/6, r0

## Trim

One trim, `caves`, shows the whole map. It has one level of caves and tunnels, and no way crosses over another.

- `cut` at 2.5 yalms over the floor takes away the cave roofs. They begin about 3.7 yalms up in the tunnels and are 8 to 12 yalms up in the caves.
- `keep` saves four boulders in the middle cave. Cut open they showed as hollow rings. This costs about one point of cover.
- `notfloor` marks the tops of these boulders. They are the four level 1 pieces of the data.

Cover passes: 98.7 % of the target, 98.6 % of all floor. No patch of floor is missing. What is still hidden lies almost all under the boulders.

## Wall lines

The defaults stay. `waist_yalm` 0.6 closed the west wall of the north cave but lost the west wall of the middle cave. `ignore_objects_sq_yalm` 3, also with `gap_yalm` 8 and `jump_yalm` 5, changed nothing. A shorter `shortest_line_yalm` (4) with waist 0.6 gave broken bits round the boulders. The gaps are in `handoff.json`.

## Remarks and findings

None in this round.

## Unsure

- Whether the boulders should be on the map. The game map leaves them out.
- The rocks at the head of the two ramps: the data counts their tops as floor, but they look too steep to climb. I left them in the count, as they hide nothing.
- The exit z1i7 lies far off this map. It probably belongs to another map of the zone; I did not look.
