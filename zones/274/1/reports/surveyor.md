# Survey report, 274/1 Outer Ra'Kaznar, round r0

## The trim
One trim, `halls`: everything more than 3 yalms over the floor is cut away. No walkable floor lies over other floor, so one picture shows the whole map.

Seven `notfloor` operations take out ornament the data counts as floor: the ledges of the carved gate front in the central shaft (two boxes, over and under the way), the tops of three door frames and of two wall lamps.

The cover passes: 99.92% of the target is visible. The wall preview has 1025 lines, no crossings and no loose ends. I kept the default tracing.

## Remarks and findings
None this round.

## Floor no picture shows
12 patches at heights 186 and 216, over the ceilings of the long halls and corner halls. Nothing is drawn there even untrimmed, and nobody reaches them. No action.

## Unsure of
- The strips the brief calls "Floor behind a door" look like slab edges behind the corridor walls. I looked at one closely in 3D and judged the rest by shape. I left them in the count and told the cartographer not to draw them as rooms (`strips-behind-walls`).
- The exit table is empty, but a `zone` marker lies just outside the closed gate in the east hall. I take the gate as the exit (`east-gate`).
- The four shaft platforms (`map_to_g` to `map_to_j`) and the six holes in chamber floors (`drop_a` to `drop_f`) read as ways to another map. That comes from the markers' names and places; I have not seen where they lead (`central-shaft`, `broken-floor`).
- The brief finds no sure alignment of the game map with the data. By eye the shapes match closely.
