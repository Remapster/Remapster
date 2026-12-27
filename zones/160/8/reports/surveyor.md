# Surveyor's report, map 160/8 (Den of Rancor), r0

## The trim

One trim, `caves`, shows the whole map: a crossing, a chamber to the west and one to the east, the round room to the north, and the way south-east to map 160/7.

- `cut` above 3: the cave roofs, the rock beam in the round room, and the cloth canopy over the crossing.
- `notfloor` in the round room: the top of the rock beam on eight pillars, about 7 yalm up, the wall posts and the top of the lantern pillar.
- `notfloor` at the crossing: the hanging cloth and the top of the lantern pillar under it.

Cover passes: 99.2 % of the target shows. "Floor no picture shows" is empty. What is still hidden is thin strips under overhanging walls. Without the two `notfloor` operations the share is 96.2 %.

The shape agrees with the game map, which draws one floor and none of the things removed.

## Wall lines

I kept the default settings. Ten other combinations were tried; none brought the west wall of the way north, and most broke the clean outline of the round room. `waist_yalm=0.6` closes the corner of the crossing but splits that outline. The missing wall is in the handoff as `missing-west-wall`.

## Remarks and findings

None this round.

## Unsure of

- The rock beam. The data counts its top as reached floor, about 129 square map units with the posts and the pillar top. It counts the hanging cloth as reached too, so I did not rely on that. I saw no way up in the 3D views, but could not test it in the game. If people can stand there, it needs a trim of its own.
- The points given for the missing west wall were read by eye from the picture.
