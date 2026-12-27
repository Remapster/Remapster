# Cartographer, 54/11 Arrapago Reef, round r1

No remarks were open. Five findings, all fixed: F001, F003, F004, F006, F007. The answers are in `replies.json`.

- The way past the exit ends at x 728, so the marker at 723,736 lies just past it.
- Five more rock columns are drawn.
- The two ways to 54/10 fade out inland, so that the shore between them has no break.
- These edits were made in the drawing itself (`scratch/r1.py`), not by a new build.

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

- North reef, x 1100 to 1147: the game map draws it as open floor. I found no way in and drew it with pale lines.
- The island at 864,1250: whether anyone can get there.
- East coast: true to a few px only.
- `svgq finish` still lists many drops without a line. Those I looked at are the sea bed steps, floating wood, low mounds and rocks named above. I did not check each one.
