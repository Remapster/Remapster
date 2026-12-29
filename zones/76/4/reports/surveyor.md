# Survey of 76/4, round r0

## The trim

One trim, `halls`, because all floor people walk on is on one storey.

- `cut` above 2.5 yalms over the floor: removes ceilings, vaults and upper walls. At 4 yalms door frames and wall ledges still hid the doorways (97.3% visible).
- `notfloor` from 7 to 21 yalms: the data counts the upper sides of ceilings, wall ledges and pillar tops as floor. The highest floor people walk on is under 6 yalms.

The cover passes: 99.97% of the trim's target and 99.8% of the whole floor. No patch of 20 square map units or more is missing. Without the `notfloor` the whole floor was at 92.0%, all of the rest being such upper sides or thin edges.

The wall lines keep the default settings. A shortest line of 6 yalms took away only 7 of 83 lines, so it is not used.

## Remarks and findings

None in this round.

## Unsure

- The closed gates: the north gate of the hall at (256, 264) and the west gate of the hall at (208, 232) were looked at in 3D. The other stubs were judged from above only.
- The two doors of the data, at (248, 296) and (264, 296), are shut in the 3D view. The game map draws the way open, and so does the trim.
- The cover reports 538 square map units of "unreached floor visible" since the `notfloor` was added. That is close to the 552 it took out, so it is probably the same surfaces counted again. The cover picture shows only one small unreached strip, at the gate at (256, 256).
