# Survey of 41/0, Dynamis - Qufim, r0

## Result
`trim.json` is unchanged. The cover passes: `field` 99.71 %, `land` 99.52 %, all reached floor 99.74 %.
These shares now measure the snow field too (4849 square map units, against 118 in the last run): the data counts the field as reached, and the floor ends at the three closings.
"Floor no picture shows" lists one place, the way west of the rocks in the north-west cave. It lies behind a closing and is left out of the map, so it needs no trim.

## The ticket
- **Closed ways (#350).** I checked the three closings in the data and in 3D: the roots in the gate to Delkfutt's Tower, the rocks in the north-west cave and the rocks in the south-east cave. The handoff gives the line where the reached floor ends at each, and says that what lies behind is left out (E-11). The last run's handoff called the field unreached and left the ways behind the closings to the cartographer; those entries are replaced. The drawing and the names are for the cartographer and the decorator.
- **Sea of Shumeyo.** A label, for the decorator. Nothing in the survey's files.

## Why the trims stay
A changed trim moves the ground under every later role, and the ticket asks to leave the rest. Two leftovers do no harm to the reached floor:
- Cuts in `field`, and one in `land`, still uncover the ways behind the closings. The wall preview traces lines along the way to the tower; the handoff tells the cartographer not to take them.
- The second target of `land` was added when its field target counted nothing. It is no longer needed.

## Remarks and findings
None in this round.

## Unsure
- In the north-west cave, rock hides the last 2 map units of floor before the closing (x 143.6 to 145.4). The handoff says so; a lower cut there would show it.
- The brief's table "Floor nobody walks" still lists the snow field as not reached, against `walkable.geojson` and the cover. I took the latter as right.
