# Vunkerl Inlet [S], map 83/0, round r1

## Round r1
- F003, fixed: the line round the ramp behind the closed gate of the eastern fort no longer crosses the mouth of the tunnel. It is now two lines, wall-74 on the west and wall-151 on the east, and the ramp's floor meets the tunnel's. Nothing else was changed.

The rest of this report is from the first drawing, round r0, which had no remarks and no findings.

## How it was drawn
- I measured the floor's edge from the height map, as the foot of the cliffs, by script. I checked it by eye against the slope, the traced lines and the game map in every part, and simplified it. The traced lines are broken into short pieces here, so most walls are new lines along them; a wall keeps the id of the longest traced line it follows.
- The ledges inside the floor, the palisades at the gates and the eastern coast were placed by hand.
- The hilltops above the cliffs are left out, as the surveyor asked. The false water edges inland are not drawn.
- All tunnels are covered ways, dashed where rock lies over them.

## On purpose
- Along the inlet there are two lines, the floor's edge and the coast, with a steep bank between them.
- The three ponds are gaps in the floor; their edge is the decorator's.
- The ramp and tunnel behind the closed gate of the eastern fort are pale: nobody reaches them.
- The bridges are 6 to 7 px wide instead of 5, so that floor shows between their edges.
- Added beyond the game map: the eastern fort, the south-east basin with the way to Rolanberry Fields [S], the southern tunnels, and the lighthouse coast.
- Low ground by the water that no path reaches and the brief does not list as floor is left out.

## Unsure
- **South-east basin (1150,1440).** Its bank is steep all along, so I drew a ledge right across. That makes the way from the map to Rolanberry Fields [S] a one-way drop. The surveyor's note speaks of a way up; I found none. Not tested in the game.
- **That ledge stops 1 px short of the wall.** Joined, it makes compose shade the basin as high ground. The gap does not show, but it is why the reach check calls the exit reachable. The better cure is in compose.
- **Coast from (1340,911) to (1430,797).** The data has no ground there; the line follows the game map loosely.
- **Lighthouse and islets.** The game map does not show them. They can go if the editors want the map closer to it.
- **Marker zone_1 (674,459)** lies about 9 px past the end of the tunnel in the data, so no floor is drawn under it. Marker zone_3 (555,1323) lies about 3 px beside the tunnel floor.

## Checks
- Lint lists loose ends: ledges that end at a ramp, the lake bridge, and lines that stop where the data does. All are meant.
- All four gates are open.
- The drops check still lists many places with no line. I went through the tallest 40 or so: pond banks and small steps in cliffs that already have a line. I did not go through the rest one by one.
