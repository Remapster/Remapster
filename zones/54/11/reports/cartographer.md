# Cartographer, 54/11 Arrapago Reef, round r0 of the regeneration run

## Remarks

- **landing-hollow**: done. The shore (wall-t6fefa) runs round the hollow by the points of the remark and ends on the hull at 973,1220. The east corner of the landing's planks (floor-20) lay up to 5 px beyond the new bank, so it is cut back to it. The rest of the landing, ledge-6 and the floor to the south are unchanged.
- **neighbour-caves-west-south**: done. (A) is floor-29 with wall-65 to wall-67, (B) is floor-30 with wall-68 to wall-70. Line ends were moved by 1 or 2 px onto the ends of this map's walls. Line 2 is drawn in two pieces, as in one piece it would close the opening at 832,1056. floor-21 to floor-25 are taken out.
- **north-east-land-unreached**: done. The two walls are split at ledge-21, and the pieces above it have the ids wall-t13adb.1 and wall-tf47cf.1. They and the five other lines named are pale.
- **neck-steps**: done in the last run and unchanged.

## A conflict to decide: floor-25

This run asks to keep floor-25 as changed on master (solid sides). The remark neighbour-caves-west-south names it among the pieces to take out. I tried both. With floor-25 left in, the west half of the new way fades out and a line closes the tunnel's end. I followed the remark, so floor-25 is gone. The sides at that opening are solid lines still, but pale. The change itself is not turned back to dashes.

## Finding

- **F012**: fixed. Both corners of floor-26 end under the shore line.

What follows is from the last runs, with new points under Unsure.

## How it was drawn

- The floor's edge comes from the walkable floor data, simplified, with shapes placed by hand for rock, wrecks, planks and floating wood. Walls that run along a traced line keep its id. 
- All ground is natural, except the three wrecks and their planks.
- The coast east of this map's data was read by eye from pictures of the whole zone.

## Left out or moved on purpose

- Three rock spurs that the data counts as floor: they are solid rock down to the water.
- Floating wood, pillars and islets in the water: listed for the decorator in the handoff.
- Room 574 as a room: it is a doorway people walk through.

## More than the game map shows

The shrine chamber with its caves, the cave at 936,860, the tunnel under the ridge, the southeast reef and an island in the southwest pool.

## Unsure

- floor-25, see above: whether its change on master was meant to outlive the remark.
- The remark's lines for the neighbouring caves were taken as given. This folder has no data of maps 54/7 and 54/8, and I did not compare the lines with a 3D view of the zone.
- At each opening to those caves a strip of 5 px without floor shows faintly when enlarged. The remark asks for that distance.
- On the northeast land (J-4 to K-6) the data has two more drops, of 2 and 3 yalms, at about 1301,571, where planks lie between its northwest arm and the rest. They are not drawn and nobody has tried them in the game.
- North reef, x 1100 to 1147: the game map draws it as open floor. I found no way in and drew it with pale lines.
- The island at 864,1250: whether anyone can get there.
- East coast: true to a few px only.
- `svgq finish` still lists many drops without a line. Those I looked at are the sea bed steps, floating wood, low mounds and rocks named above. I did not check each one.
