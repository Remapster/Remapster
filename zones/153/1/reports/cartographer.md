# The Boyahda Tree, map 153/1: cartographer, round r0

A run for a regeneration ticket. I went on from the drawing as it is on master; the changed floor-5 is untouched.

## Remarks and findings
- **burrow-and-chamber-gap** (done): the west wall of the east chamber (wall-45) and its floor (floor-3) now run over (1352,1274), (1350,1290) and (1353,1305). The end of the burrow (wall-46) stays. The middles of the two lines are 10 px apart at the narrowest point.
- **F002** (fixed): the floor's edge has the same points as the bank lines of both islands.

## Also changed
- A ledge across each of the two tunnels from map 153/2, at 512,816 (ledge-7) and 848,1152 (ledge-8). The step data and the height map show a face there of about 4 to 5 yalm, too steep to climb, and the brief marks both passages as arrive only. Both need a red one-way arrow, which is the decorator's; the handoff says so.

## Left as it was
- F001, the pool edge at the west tunnel mouth, is the decorator's. I did not move the floor there.
- All other walls, ledges and floors.

## Checks
- `svgq.py reach`: both exits reachable, floor at all three passages. It names two islands, the tunnel floors between the new ledges and the pools. Both are meant.
- `svgq.py lint`: 11 loose ends, the free ends of platform lips and island banks, as in the last run.
- `measure.py drops`: 55 drops beside walked floor with no line. I did not look at each in this round.

## Unsure
- The two new drops are measured from the data, not tried in the game.
- Still open from the last run: whether the feet of the great trees should be outlined, as the game map draws no tree, and whether people can get up the rock banks that are left out.
