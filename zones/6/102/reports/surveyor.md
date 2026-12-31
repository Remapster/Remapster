# Surveyor's report, 6/102 Bearclaw Pinnacle, r0

**One trim, `pinnacle`**, shows the whole map: the ice tunnel, the ice hall and the chasm. No walkable floor lies over other floor, but for two ice shelves that are no way.

- `cut` 3 yalms over the floor: takes off the rock roof of the tunnel and the ice over the hall and chasm.
- `notfloor` twice: the tops of two small ice shelves with icicles, 5 to 8 yalm over the tunnel floor. The cut then removes them.

**Cover:** passes, 99.7% of the target visible. The one patch listed under "Floor no picture shows" is the larger of the two ice shelves.

**Remarks and findings:** none this round.

**Tracing:** left at its defaults. The settings for natural walls had no effect: `waist_yalm` 0.5, 2 and 5, `reach_yalm` 4 and 6, `gap_yalm` 8, `jump_yalm` 6, `shortest_line_yalm` 4 and 40 and `smoothing_px` 0 all gave the same 15 lines, and so did the city-wall-tracer alone. So the natural tracer adds nothing on this map. That may be a fault in the tool; I did not find the cause. `city_shortest_line_yalm` 2 adds 9 short lines, mostly doubles, and closes no gap.

**Unsure of**

1. Whether players can get down into the chasm in the game. The data says its bottom is reached.
2. Whether the tunnel past the exit z062 belongs to the map, or is only the way past the exit.
3. There is no game map to compare with.
