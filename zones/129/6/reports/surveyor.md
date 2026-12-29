# Survey of 129/6, Ghoyu's Reverie, round r0

## The trim

One trim, `caves`. The map is one connected cave floor with no floor over other floor, so it needs no second one.

- `cut` above 2 yalms: the cave ceiling and the overhanging upper walls. At 3 yalms the overhang hid 2.5% of the floor and the cover failed.
- `drop` of five rock plugs (mesh `eli_t_ed2`), one in each passage. The floor runs on under them, and the brief lists each spot as a passage.
- `tracing.waist_yalm` 0.6 instead of 1: it closes a gap in the east wall of the south stem, px (1066, 1088) to (1087, 1112). The number of lines stays at 5, and they end only at the passages.

## Checks

- The cover passes: 99.69% of the floor shows, and "Floor no picture shows" lists nothing. What stays hidden is thin strips under the walls.
- The shape agrees with the game map: three arms, the round chamber, the lower crossing and the south end. By eye the game map sits about 1 to 2 map units to the south-east of the data.

## Remarks and findings

None in this round.

## Unsure

- The plugs may be how the game closes a passage at times. I opened all five because the brief lists them as passages; the game map draws those ends closed.
- The two upper-level pieces of the brief are a boulder and a standing rock. I left them in the picture and in the count, since the style guide does not name rocks as "not floor", and explained them in the handoff. If they turn up as upper floor, a `notfloor` on `kai_w09_h` and `kai_w06c_h` is the thing to try.
