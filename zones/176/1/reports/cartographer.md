# Sea Serpent Grotto, map 176/1, round r0

First drawing. There were no remarks and no findings.

## How it was drawn
- The cave walls follow the edge of the rock in the trim `caves`, drawn in by 1.5 px and simplified. A script, `scratch/build.py`, made them; I then compared most of the map with the pictures. Where a wall runs along a traced line it keeps that line's id, so many traced lines count as moved.
- The ledges, the walkway, the bridges and the hollows were placed by hand from the heights.
- All seven doors have their true width, with short walls on both sides.

## Differs from the game map on purpose
- Added, because people walk there: the way to Norg, the plank chamber with its tunnel, and the two tunnels to the raised walkway of the south chamber.
- The way to Norg ends a little past the zone line; the data goes on further.

## Left out on purpose
- Five burrows in the south-east chamber, which lead nowhere.
- Ledges round the shallow gravel dips, and (until r2, see F005) at the step from the planks down to the rock east of them (0.87 yalm on the floor people stand on, though the height map shows 1.1 to 1.5).
- `svgq finish` still lists over a hundred drops with no line. Many of the tallest are in the trim `under-bridges` outside the south chamber, where the surveyor says not to use it. Others lie past the Norg zone line. I did not look at each of the smaller ones.

## Unsure
- The three green hollows: I left them open for water. The surveyor saw only bare rock in them.
- The gravel dips have a rim of up to about 1.5 yalm in places, over the climb of 1 yalm.
- Straight, built walls round the plank chamber: the floor is planks, but the wall itself is rock.
- The height tone is the automatic one and hardly shows on this map. Setting it by hand made a patchy tone in the east ring, so I took that back.

# Round r1

- **F001**, fixed: the raised stage in the plank chamber has its ledge along y 652, open at the rope ramp (x 378 to 387). I had missed this drop in r0.
- The planks' east edge was measured again because r0 gave its height without saying that the height map disagrees. It kept no line in r1; r2 changed that.
- `svgq lint` now names the short piece of ledge west of the ramp as a stub and a loose end; it is meant.
- Nothing else in the drawing changed.

# Round r2

- **F005**, fixed: the planks' east edge has its ledge (`ledge-43`), as on map 176/3. It goes on along the east side of the stairs to the rock wall, where the drop is taller. The stairs stay open.
- This reverses my choice of r0 and r1. The floor people stand on drops only 0.87 yalm there, under the climb of 1 yalm, and by that measure people can step back up. Map 176/3 has the same step with a line, so the two are now drawn alike.
- Unsure: whether such a step should have a line at all. If not, it should be taken out on both maps.
- Nothing else in the drawing changed.
