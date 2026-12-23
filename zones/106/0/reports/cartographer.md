# Cartographer's report, 106/0 North Gustaberg, round r0

There was no feedback and there were no findings.

## What I drew

- The edges of the land come from the walkable floor, rounded and simplified. Where such an edge lies along a traced line it has that line's id. The ledges of Zegham Hill and of the hill at (915, 1165) are the traced lines, cleaned and joined.
- The cliff between the low west and the high east is one line along its top edge. The low land runs up to it.
- The gorge has its rim, its shores, the two bridges and, dashed, the backs of the lower banks under the land.
- The cave behind the waterfall and the two tunnels in the west are covered ways with dashed sides.
- The ways past the exits are short pieces. To South Gustaberg and the Konschtat Highlands they go about as far as the game map draws them, though the data has more floor there.

## Moved or left out on purpose

- Small posts, fences and steps, and holes in the floor under 60 square yalms.
- The square ends of the terrain, and the cliffs behind the first edge.
- The tops of the hills nobody can walk up have no floor.
- No slope lines: I saw no gradual slope that clearly asks for one, but I did not measure every slope.

## Checks

`svgq reach`: every exit is reached. The islands it lists are the high land beside the waterfall, where the dashed cave lines and the creek enclose a piece, the north tunnel with the bank beside it, and slivers at the rims.
`svgq lint`: the loose ends are the ramps of the hills and creek ends that stop at a ledge.
The drops check still lists many drops with no line. I looked at the tallest only, not at each.

## Unsure

- Whether the terraces of Zegham Hill are too much beside the simpler game map.
- Whether the dashed backs of the gorge banks help, or crowd the rim.
- The cave behind the waterfall has lines but no floor of its own.
- The rim at the far west end of the gorge, from x 438 to 412, is drawn by eye.
