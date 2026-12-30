# Cartographer's report, 106/0 North Gustaberg

## Run of 2026-12-30, round r0 (regeneration ticket)

- zegham-hilltop-step: done. The ledge line (ledge-1) runs along the rock step at the points the remark gives, with both ends open. The height map agrees: about 60 yalms on the hilltop, 64 to 67 on the neck. The floor is as it was. The decorator is told to move the name Zegham Hill to the west.
- Moved with it, which the remark does not ask: one corner each of ledge-tbb4c1, (1268,882) to (1270,881), and ledge-t25933, (1268,910) to (1270,911). The strips where people walk round the step are only 3 to 4 px wide there, and the lines nearly touched.
- Nothing else changed. I looked at the whole preview once and at Zegham Hill's top closely; I did not go over the other areas again.
- `svgq reach` lists the same 23 problems with and without this change. Three of them are the exits z2y4, z2y6 and z2ya: the low west and the high east are apart on this map, with the cliff between them. So "every exit is reached" under Checks below no longer matches what the tool says.

Unsure: whether people really get through the two strips. The heights allow it and the remark says so, but nobody tried it in the game for this run.

The rest of this report is from the run of 2026-12-23, rounds r0 and r1.

## Round r1

- F001: the north mouth of the timber bridge is open; wall-24 starts at the bridge's east side.
- F002: at the Palborough exit and the two Oldton exits the walls end on the corners of the ways past.
- F003: the folds at the line ends are gone. I also took small folds out of seven more ledges on Zegham Hill, which no finding named.
- The brief changed only by the notes from my own handoff, so nothing else moved.

There was no feedback in either round.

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
