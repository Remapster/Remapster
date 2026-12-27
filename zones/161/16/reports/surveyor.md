# Surveyor's report, map 161/16 (Castle Zvahl Baileys), r0

## The trim
One trim, `main`. The map is one square rock hall: four raised quarters (-19), a cross of sunken ways (-23), four ramps and a teleporter pad in each quarter. No floor people walk on lies over other floor, so one trim is enough.

- `cut` 3 yalm over the floor: the ceiling at -6 and the upper parts of columns and walls.
- `notfloor` from -15.6 up: bulges of the rock walls and columns that the data counts as floor, 4 yalm and more over the quarters.

Cover: passed, 99.6 % visible. Before the `notfloor` it passed too, at 99.1 %; the operation is there because the bulges are no floor, not to pass. "Floor no picture shows" lists nothing.

## Remarks and findings
None in this round.

## Unsure of
- **Wall lines.** The preview has only 4 short lines (33 px). I tried cut heights from 1 to 8 yalm and nine tracing settings, some of them together. The best, `city_shortest_line_yalm` 2, gave 34 lines, mostly column feet and pad claws and only scraps of the real edges, so I kept the defaults. I do not know why the tracer misses them. The cartographer must draw them by hand (handoff `walls-by-hand`, `ramps`, `centre-ribs`).
- **The positions in the handoff** are read from the height picture, to about 2 px.
- **The rims of the quarters and the ribs** (about -18) still count as floor in the trim. I left them, since they join the quarters' floor without a clear edge.
- **The hall is very small on the sheet**, about 148 px of 2048, as on the game map.
