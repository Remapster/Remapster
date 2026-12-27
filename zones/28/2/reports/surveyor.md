# Surveyor's report, 28/2 Sacrarium, r0

## Trims

- `halls`: the whole map. Ceilings are cut 3 yalm over the floor. Where nobody reaches the floor in the east, that cut has no floor to follow, so cuts at a fixed height open those ways. Two rock doors are dropped, since a door is an opening.
- `low-ways`: only the two low ways in the east (floor at -8), which pass under the upper way (floor at 8). Everything else is cut away.

## Cover

Passed: `halls` 99.9 %, `low-ways` 100 %, all reached floor 99.8 %. "Floor no picture shows" lists no place of 20 square map units or more.
A first version with one trim passed too, but lost the north part of the upper way, which the game map draws. That is why there are two trims.

## Remarks and findings

None in this round.

## Unsure

- How far to draw the unreached ends in the east. The game map stops sooner than the data does. Both trims show all of it; see `unreached-north-east` and `unreached-south-east`.
- The game map has no clear shift against the data, so I compared shapes with it and not exact positions.
- The wall lines keep the defaults. In `low-ways` the far east ends have no line; `halls` has lines for them. The furniture, shelves and pits also give lines.
- A short line may be left across the opening at (256, 215).
