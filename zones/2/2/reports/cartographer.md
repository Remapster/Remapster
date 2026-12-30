# Report, map 2/2, Carpenters' Landing, r0

## Finding F003 and the regeneration ticket (#323, the bay at (1088,1057))
- **Headland taken out:** nobody gets to the headland east of the North Landing. The reached floor ends at about (1041,1067), and past it the data has only steep rock at the foot of the cliff. The game map leaves the headland without floor colour too.
- **Landing closed:** its floor (`floor-4`) and south wall (`wall-t03c99`) now end at (1046,1066), on the shore.
- **Shore moved:** from there to (1124,1072) the shore (`wall-t653f3`) follows the game map, up to about 9 px from where it was. It is one dark line with bare paper behind it.
- The ticket's other three places are on map 1, not here.

## Remark river-course
- Kept, and now carried out on the headland as well. The landing stays on the data, and the east bank stays left out.

## Remark west-bank-strip
- Kept as it was: only the dark shore is drawn from I-9 to J-9.

## Unchanged
- Everything else. The drawing differs from the last one only in the three shapes named above.

## For the decorator
- `water.river` still has the old points round the headland. The handoff headland-left-out lists the new ones. Until it follows, the water and the shore do not match there.

## Checks
- The four loose ends are the open ends of the river.
- The ways to 2/1 with no floor are cliff tops, the river bed and the banks left out. The handoff names them as meant.
- The door _02u belongs to the ferry and needs no opening.
- The check lists 53 drops with no line beside walked floor, the tallest 7.1 yalms. They were not looked at one by one, because remark west-bank-strip wants the rest to stay as it is.

## Unsure
- At the north end of the landing, round (1050,912), the floor runs out in a thin point that `reachable.geojson` has out of reach. The game map colours the landing to about there, and no finding names it, so it stays.
- The game map is coarse, so the headland's shore is read from it to about 2 or 3 px.
- The drawing of 2/1 is not in this folder, so the join was not checked against it.
- The east shore south of about (1295,1147) is not on the game map. It is a smoothed form of the data, and past y 1184 it is by eye.
