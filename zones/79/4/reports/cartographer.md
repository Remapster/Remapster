# Caedarva Mire, map 79/4, round r0 (2026-12-29)

## Remarks
- east-basin-south-ledge: done. ledge-10 and ledge-11 are one ledge now (ledge-10), from wall-6 to wall-5 without a gap. The floor of the east basin ends at it. The strip south of it, down to y 1024, is gone, with the pieces of wall-5 and wall-6 beside it.
- both-basins-floor: nothing to change. The north basin, and the east basin down to the ledge, stay floor.

## Moved on purpose
- Across the old gap the ledge runs straight. That fits the drop in the heights, checked at x 1162 and 1165.
- At its west end the ledge now meets wall-6 at (1124, 999). The old corner at (1131, 1002) made a blot of ink once the wall south of it was gone. This moves the line by up to 5 px.
- Nothing else on the map changed.

## Unsure
- The east basin still ends open in a straight edge at y 924. The remarks do not speak of it; the data has no floor north of it, though the ground goes on. Not tried in the game client, as far as the remarks say.
- The coasts are read from a game map of 512 px, so they are good to about 4 px.

## Reports
- `reach` is clean. `lint` names 18 open line ends, all outside this change: the ledges' gaps, the basin's end at y 924 and the coast lines.
- `doors` and `drops` still list places. The three doors are as in the last run; the drops were not each looked at again.
