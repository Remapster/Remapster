# Surveyor's report, 72/6 Alzadaal Undersea Ruins, r0

## The trim

One trim, `halls`: no walkable floor lies over other floor, so one is enough.

- `cut` above 3: ceilings and roofs.
- `notfloor` from 7.5 to 20 yalms: cornices, vault ribs, tops of arches and piers. Seen in 3D: narrow ledges on the walls with no way up. They counted as floor and held the cut up, so pieces of arch stayed standing.
- `notfloor` on `ar_ts_pole01_h`: the tops of the four posts round the north basin.

Cover passes: 99.9% of the target, 99.8% of all floor. "Floor no picture shows" lists nothing. Before the two `notfloor` operations it was 98.1% and 93.6%.

Wall lines: defaults. One ledge line is missing (`ledge-gap-north`). `shortest_line_yalm` 5, `city_deepest_line_yalm` 12 and `cliff_drop_yalm` 0.6 were tried: the first only added short pieces by its counts, the others changed nothing.

There were no remarks and no findings.

## Unsure

- How people get between the main hall and the sunken west hall. I found no stairs in the data; the marker map_to_g is in the sunken hall and teleporter_b at the north basin, which may be the way.
- The corner piece past the exit (`past-the-exit`) is left visible and in the target. I read it as the way past the exit, from the exit's position and the game map.
- The cover reports 98.1 square map units of "unreached floor visible" since the `notfloor` operations. That is close to the 99.6 they took out, so I take it to be the same floor, but did not prove it.
