# The Boyahda Tree, map 153/1: cartographer, round r0

There were no remarks and no findings.

## What I drew
- One natural floor on level 0, with uneven walls, simplified from the measured floor. No rooms, bridges or hidden walls.
- The west cave, its tunnels, the north chamber and the north-east tunnel, which the game map leaves out.
- Two drops that cross a way: between the middle and south halls (877,886) and at the north crossing (1275,895). Both need a one-way arrow.
- The lips of six low platforms, the steep banks of both islands, and the feet of the two great trees.
- Openings at both exits and at the three passages to map 153/2, with a short piece of floor past each.

## Left out on purpose
- Root spikes, mushroom feet, and roots that hang over tunnel mouths.
- Steep banks of rock beside the platforms, on the shore and in the east chamber: the wall runs along their foot.
- The narrow, raised south tail of the burrow at 1335,1310.
- Floor under the two streams and pools, which is open for the decorator's water.

## Checks
- `svgq.py reach`: both exits reachable, floor at all three passages, no island.
- `svgq.py lint` names 11 loose ends. All are free ends of platform lips and island banks, where the ground slopes, and are meant.
- `measure.py drops` still lists 202 drops beside walked floor with no line. I did not look at each. Those I compared with the step picture are mushroom feet, roots and the rims of walls.

## Unsure
- Whether the tree feet should be outlined, as the game map draws no tree.
- Whether people can get up any of the rock banks I left out; the walkable data has floor on them.
- The two drops are measured from the geometry, not tried in the game.
- The exit labels of the preview lie over tunnels. Placing them is the decorator's.
