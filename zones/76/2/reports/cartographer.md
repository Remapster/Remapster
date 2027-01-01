# Report, map 76/2 (Silver Sea Remnants), round r0 of the regeneration ticket

## Remarks
- **ticket-2026-12-31**: done. `wall-16` and `wall-20`, the outer walls of the two round south ends (G-10 to G-11, I-10 to I-11), have `data-unreached="1"` and show pale. `ledge-1`, `ledge-2` and the walls of the halls keep full strength, the floor stays, and no red arrow is asked for. I checked the data: `stops.geojson` has an unseen wall along each balcony edge, both ways, and the brief lists both grounds as out of reach.

There were no findings. Nothing else in the drawing changed.

## Handoff
`apse-drop-west` and `apse-drop-east` said that these walls keep full strength. They now say why the walls are pale, and that no arrow belongs there.

## Left out on purpose, as before
- The terrace, rocks and discs outside the pillars; nobody walks there.
- Small alcoves in the room walls, column feet, low plinths and teleporter platforms.
- The columns at the hall centres, in two rooms and beside the balconies: they are in the data, but not on the game map.

## Unsure
- The game map gives the two round ends its floor colour. F-03 leaves such a case to an editor; I followed the remark. I cannot see the zone's other maps or 73/2, 74/2 and 75/2 from here, so I did not compare them.
- Whether the left-out columns stand there in play.
- The names of the area groups are my own, by position.
- In the preview the top of each pale side wall keeps full strength for under 2 px where it meets the hall, at (844,1342), (948,1342) and the same in the east. My lines end on the hall's corner points, so I take it for the way compose joins lines, and left it.

## Checks
Lint, reach and doors are fine (10 of 10 doors open; the three islands are meant). The drops check lists 8 edges of 1 yalm with no line: they are the teleporter platforms in the rooms at (896,1152) and (1152,1152), left out on purpose.
