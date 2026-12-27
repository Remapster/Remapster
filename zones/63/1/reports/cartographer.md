# Lebros Cavern, 63/1: cartographer, rounds r0 and r1

## Round r1
F001, fixed: the ledges of the three big pools now follow the C-shaped lava, and the rock inside each is hall floor with its neck open. In r0 I had simplified them to closed rings, which shut those necks. The hall wall beside the south-east pool (wall-t8c6a1, near 1064,1071) moved out by about 2 px, to where the rock ends in the data, so that the strip between it and the lava stays open. Nothing else in the drawing changed; `brief.md` only gained my own handoffs.

Round r0 had no remarks and no findings. The rest of this report describes that drawing, corrected where r1 changed it.

## What I drew
- All ground is rock, so all floor is natural ground and all walls are natural lines. The big rock blocks between the ways stay closed.
- The two gorges are pits (W-12), split by the rock bridges and by the ramp in the south gorge. Their rim, which the traced lines mostly miss, comes from the texture picture.
- Five lava pools in the great hall have a ledge: the three big ones and the two round ones. By `mg view`, the ground over them lies about 1.1 to 2.5 yalm under the floor beside them. The surveyor's note has the round ones level with the floor; they measured 7.9 against 9.0 to 9.5 yalm.
- The four passages are open, with a short way on. All four are marked as covered, because the zone's geometry has a rock gate across each. compose had dashed only two of them.

## Moved or left out on purpose
- The false straight lines at the edges of the lava squares are cut, as are the lines round unreachable shelves.
- Bridges, ledges and the ramp are up to about 2 px wider than in the data, so that floor shows between their lines.
- Notches in the gorge rim and the small rocks in the two round pools are left out.
- Six smaller pools have no line: the ground over them is less than 1 yalm lower.

## What the checks still say
- `doors` calls _1r1 and _1r2 "wall through". The tunnel walls run along the sides there, and the openings are 27 px for doors of 24 px.
- `drops` lists places beside walked floor with no line, the tallest 3.3 yalm at 849,1043: a bulge of rock in the wall. The next ones are the small pools (measured down to the lava, not to the ground over it) and the sills at the gates. I looked at the tallest entries only, not at all of them (60 in r0, 40 in r1).

## Unsure
- Whether people can really stand on the ground over the lava pools. If not, the five ledges should be pits.
- Whether the narrow ledge west of the ramp's top (px 985 to 1000, 1210 to 1215) can be walked. It is drawn as floor.
- Whether the ways past the passages should be dashed or solid.
