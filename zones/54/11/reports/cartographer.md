# Cartographer, 54/11 Arrapago Reef, round r0 of the regeneration run

No findings were open. One remark was new: **neck-steps**, done.

- J-5: `ledge-21` runs from wall-t13adb at 1281,692 to wall-tf47cf at 1285,714, by the points of the remark.
- J-9: `ledge-22` runs from wall-12 at 1207,1098 to wall-t9603a at 1228,1091, by the points of the remark.
- The height map and the drops in the data agree with both lines: the ground falls by about 2 yalms, to the west in J-5 and to the south in J-9. The handoff asks the decorator for a one-way arrow at each.
- Nothing else in the drawing changed. What follows is from the last run, with new points under Unsure.

## How it was drawn

- The floor's edge comes from the walkable floor data, simplified, with shapes placed by hand for rock, wrecks, planks and floating wood. Walls that run along a traced line keep its id. The script is `scratch/build.py`, its shapes `scratch/data.py`.
- All ground is natural, except the three wrecks and their planks.
- The coast east of this map's data was read by eye from pictures of the whole zone.

## Left out or moved on purpose

- Three rock spurs that the data counts as floor: they are solid rock down to the water.
- Floating wood, pillars and islets in the water: listed for the decorator in the handoff.
- Room 574 as a room: it is a doorway people walk through.

## More than the game map shows

The shrine chamber with its caves, the cave at 936,860, the tunnel under the ridge, the southeast reef and an island in the southwest pool.

## Unsure

- The northeast land (J-4 to K-5) now has no drawn way in. The data calls it out of reach, the game map draws it as floor. I kept its lines at full strength; an editor has to decide whether they should be pale (F-03). The wreck of map 54/10 ends close to its southeast shore, at about 1395,700; I cannot tell whether people can jump across from it.
- On that same land the data has two more drops, of 2 and 3 yalms, at about 1301,571, where planks lie between its northwest arm and the rest. They are not drawn and nobody has tried them in the game.
- The ways past the five tunnel mouths are drawn straight. The tunnel at 1056,1293 really bends west after about 20 px, and the one at 832,1056 splits round a rock at about x 805.
- North reef, x 1100 to 1147: the game map draws it as open floor. I found no way in and drew it with pale lines.
- The island at 864,1250: whether anyone can get there.
- East coast: true to a few px only.
- `svgq finish` still lists many drops without a line. Those I looked at are the sea bed steps, floating wood, low mounds and rocks named above. I did not check each one.
