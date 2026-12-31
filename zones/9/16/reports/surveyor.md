# Pso'Xja 9/16, survey, round r0 of the regeneration for the coloured portals

`halls` changed: the two east corridors now end at their portals. `shaft-floor` is as before.

## Trims
- `halls`: three square rooms, the corridors, and the walkway, bridge, ring platform and balcony of the round hall, all near height 0. Everything above 3 yalms is cut. The hall floor 16 yalms down is dropped: with the same paving, the walkway could not be told from it.
- `shaft-floor`: the floor of the round hall at -16. Everything above -10 is cut.

## Remark only-the-floor-players-reach: done
- The bend behind the portals (map units x 284 to 300, y 211.5 to 236.5) is marked `scenery`, which takes it out of the floor count.
- `scenery` alone left it in the picture, so a `drop` removes it there too. The drop starts at x 284.8. From x 284 it cut jagged holes in the floor before the portals, as it takes whole triangles. So 0.8 map units (3 px) past each portal still show.
- In the preview all four corridor walls end at x 284.
- The fading pieces and the coloured waves are for the cartographer and the decorator.

## Not floor
- Wall mouldings (4 to 6), ceiling ledges (14) and the ledge under the dome (18), as before.
- Collision sheets at -0.8 and 0.05 in the open air of the round hall, as before. New: their four corners round the ring platform, 18 square map units. Nothing is drawn there down to the deep floor. They were left empty in the cover until now; without the bend in the count they took `halls` under the limit (0.976).

## Cover
Passes: halls 0.994, shaft-floor 0.9995, whole floor 0.994. It would not pass without the four new corner boxes.
"Floor no picture shows" lists four places: the bend, the sheets, the ledge under the dome and the mouldings. All are meant.

## Findings
None for the surveyor this round.

## Unsure
- That nobody reaches the bend is taken from the remark, which reports a test in the game. The data's own walker does reach it, as it passes the portals.
- Whether the collision sheets can be stood on, or the parapets jumped, in the game.
