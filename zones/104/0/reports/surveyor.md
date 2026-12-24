# Jugner Forest, 104/0: survey, round r0

One trim, `forest`. The floor lies on one level, so no second trim is needed.

- `cut` 4 yalms over the floor: takes away the tree canopy and the hills.
- Three `notfloor` boxes: steep hillside over three cave tunnels. The data counts that slope as floor, so the cut spared it and the tunnels were hidden. They take 34 square map units out of the count.
- `tracing.shortest_line_yalm` 12 (default 8): fewer short strokes on open ground, 521 lines to 417. The length drops from 23150 to 22138 px; the long edges stay, by eye.

Cover: passed, 99.92% of the floor shows. The rest is mostly tree trunks, rocks and small bits of cave roof.
The cover names one patch no picture shows, at [243, 270]: a hill nobody reaches.

There were no remarks and no open findings.

## Unsure

- The cave at [250, 388] has no exit in the data. I kept it as floor.
- An earlier review says fallen rocks close the valley to King Ranperre's Tomb. I did not check that; the trim shows its floor either way.
- The wall lines follow the three tunnels only in pieces.
- `mg trim` settings do not remove the straight lines at the ends of terrain tiles; the cartographer must leave them out.
