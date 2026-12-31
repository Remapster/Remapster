# Surveyor report, map 77/5 (Nyzul Isle), r0

## The trim

One trim, `chambers`: 16 square chambers with the corridors between them. No floor people walk on lies over other floor, so one is enough.

- `cut` above 3: takes off ceilings, upper walls and door lintels.
- `notfloor` from 6.4 to 19 yalm: the tops of walls, cornices and partitions. The data counts them as floor (nearly all of level 1), but in 3D they are ledges 6.6 to 9 yalm up, with no way onto them. The highest real floor is at about 5, so the band touches none.

Cover: passed, 99.98 % of the target and of all floor. All places under "Floor no picture shows" are these wall tops.

Tracing stays at the defaults. `tracers=city-wall-tracer` gave the same number and length of lines.

## Remarks and findings

None this round. There is no game map to compare with.

## Unsure

- Six doorways have a door panel and nothing behind them (`shut-door-1` to `-6` in the handoff). I took them as shut for good, because the brief lists no door and no exit there.
- Four places look like passages from above but are solid wall in 3D (`no-way-1` to `-4`). The walkable floor data has floor behind those walls.
- The brief says people reach the wall tops. I found no way up, but looked at samples, not at every wall.
