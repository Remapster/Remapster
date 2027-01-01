# Caedarva Mire, map 79/4, round r0 (2027-01-01)

## Findings
- F005: fixed. The inner hill (wall-8) now reaches the hedge in the west and south, and there is no way round the end of ledge-6 any more.
- F006: fixed. The south-east wall (wall-7) follows the hedge, from ledge-3 down to the tunnel's mouth.

## Remarks
- east-basin-south-ledge: done in the last run and still so. ledge-10 is one ledge from wall-6 to wall-5, with no floor south of it.
- both-basins-floor: still so. Both basins are floor, and the ways into them are open.

## Changed on purpose
- The lower leg of ledge-6 and the upper part of ledge-4 are part of wall-8 now, so that no line is drawn twice. What is left of the south end of ledge-6 is ledge-18, 6 px long. The heights show its drop down to y 1013.
- ledge-6 meets the hill at (976, 969). That leaves out a sliver of floor about 4 px wide between the ledge and the hedge.
- The neck above the tunnel is narrower than before, about 10 px at its narrowest, as in the data and on the game map.
- The red arrows are the decorator's, and nothing of them was changed here.

## What follows from it
- The north half of the hollow, with both basins, is now joined to the south by two drops only: in down ledge-3, out down ledge-6. The data says the same. `reach` would call this an island; the handoff north-half-by-drops marks it as meant.

## Unsure
- The hedges come from the collision data and the game map. Nobody tried them in the game.
- wall-1 also stands up to about 15 px outside the ground people reach, in the west (y 966 to 1012) and the south (x 981 to 998). No finding names it, so it is unchanged; see the handoff hollow-west-strip.
- The east basin still ends open in a straight edge at y 924, as before.
- The coasts are read from a game map of 512 px, so they are good to about 4 px.

## Reports
- `lint` names 18 open line ends, as many as before: gaps in ledges, the basin's end at y 924 and the coast lines.
- `doors` names the same three doors as in the last run. `drops` lists 40 places, one fewer than before; they were not each looked at again.
