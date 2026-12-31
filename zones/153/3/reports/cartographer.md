# Report: cartographer, 153/3, r0 of the regeneration run

## This round
- hall-step-ledge: a ledge (ledge-15) right across the way between the north hall and the middle hall, from wall to wall. It follows the points of the remark, but for the east end: that is on the wall corner at (920, 1029), not at (916, 1024). The height map has the step there at y 1030 to 1031, and floor of the upper side runs on down to it.
- stream-shelf-wall and F008: one wall (wall-28) along the old ledge-8, with the floor behind it and the piece of wall-tc6950 between its ends gone. The floor south-east of the stream is a piece of its own now (floor-9), with the same edge as before.
- cliff-top-bare: the floor on the cliff top west of the pond is gone, and its outer wall has full strength. The line down to the pond stays.
- I went through the drops in stops.geojson. All have a line but the way east to map 2: see below.

The rest of this report covers the whole drawing.

## What I drew
- All floor in the data, also what the game map leaves out: the west chamber with its pond and island, the tunnels to it, the way north to map 4, the way east to map 2, and the south-east tunnels with the exit to the Cloister of Storms.
- All walls as natural walls. I set the points by hand from the walkable floor and the traced lines, with small nooks left out.
- The two banks across the tunnels, at (900, 1412) and (1155, 1285). Both are about 3 yalm high, and the 3D views show them. The game map has neither.
- Ledges at five mounds along the chamber walls, across the way between the north and the middle hall, round the hillock in the stream, and across the blind side tunnel.
- Gaps in the floor for both waters. Their edges come from the dark area in the texture.

## What I moved or left out on purpose
- East side of the west pond: the wall stands at the foot of the rock. The strip of walkable data on top of it is left out, and so is the small dark hole behind the roots.
- The way east to map 2 has no ledge: it is a smooth slope, too steep to walk up only between x 1062 and 1075, with no sharp edge in the height map or in 3D (W-05). The handoff tells the decorator that it may be one-way.
- The tunnel at (800, 1405) ends closed, as the surveyor says.
- Rock at (1262, 1374) and (982, 1532) counts as wall: its top is 7 to 9 yalm over the floor.
- Single roots, boulders and the small level 1 and 2 pieces have no line.

## What I am unsure of
- Whether people can wade the stream and the pond. The south-east part of the north chamber, the way east, the island and the whole south-west chamber with its tunnels depend on it.
- Whether the west pond has a waterfall at its west end.
- Whether people can climb the bank in the blind side tunnel. The walkable data runs over it but only along x 1336 did I find a rise without a jump, at about 50 degrees; in 3D it is a rock face.
- Whether the short jog in the wall at (902, 813) should be smoothed. The remark and F008 both name that point, so I kept it.
- Whether people can get back up the step between the two halls. I went by its height of about 2.4 yalm and the simulated walker, not by a try in the game.
- The rock bank at the west wall between y 726 and 800: its top, about 8 yalm over the floor, is still inside the wall line, as on the game map. No finding asks for a change there.
