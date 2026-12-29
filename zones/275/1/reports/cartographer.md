# Report, map 275/1, round r1

## Finding F001: fixed
The finding is right. In r0 the corridors were 12 px wide because the walls were measured in 3D from 5 yalms up, where the trim on the walls hides the floor at their feet. Seen from just over the floor, the walls stand at the edge of the walkable floor.
- All corridors are 18 px wide.
- All seven chambers are full octagons, 54 px across, with their slanted sides running to the corridor's mouth.
- The big hall keeps its shape: its diagonals were checked again from just over the floor.
- Door frames stand at every mouth, so short wall ends narrow each of them.
- The ways past the three passages are 18 px wide too.

## Drawn
- The big hall, seven chambers and the corridors. All floor is laid stone, so all walls are built and straight.
- Three passages, open: east to 275/2, south to 275/4 and south to 275/5. The game map draws the two southern ones closed.
- A ledge in the big hall along the foot of the slope, x 857 and y 953. The surveyor's note calls this a walkable slope. The heights, the walkable floor and the 3D view all show it ending in an upright face of about 3 yalm, which is more than people can climb (1 yalm).

## Left out on purpose
- Plinth ends behind the hall's walls, the blocks on the slope, and the edge of the slope's top.
- The hole with the tree root in the south-east chamber of the ring.

## Unsure
- Door frames: the other maps of the zone are not in this folder, so whether they draw the narrow mouths the same way is not checked. In ink the openings are 9 to 11 px, a little under the door's 12 px: compose removes shorter wall ends at two of the mouths, so those two are the narrower ones.
- The ledge in the hall goes against the surveyor's note and is not on the game map.
- The root's hole: about 7 px wide and mostly full of roots. The walkable data has a scrap of floor at its bottom, so W-11 could ask for it to be drawn.
- The three passages have solid sides (`data-covered="no"`); compose dashed the two southern ones by itself.
- The height tone in the west corridor changes in a small rounded patch at its bend, near (728, 892). That is compose's shading.
