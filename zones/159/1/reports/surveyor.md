# Survey of 159/1, Temple of Uggalepih, round r0

One trim, `halls`. No walkway lies over another on this map, so one is enough.

- `cut` 2.5 yalms over the floor: ceilings, vaults and door lintels.
- Ten `notfloor` boxes: ledges on walls, pillars and lintels and the garden's window sills, which the data counts as floor. With them counted, the cut left the lintels standing. Each box starts at least 2.5 yalms over the walkway in it; the stairs were kept out of the boxes, or lie under their lower limit.

Cover: passed. 99.94% of the target and 99.77% of all reached floor show. "Floor no picture shows" lists 7 places, all of them ledges marked as no floor.

Tracing: defaults. `city_deepest_line_yalm` 20, `waist_yalm` 0.5, `reach_yalm` 4, `city_shortest_line_yalm` 2 and `cliff_drop_yalm` 0.5 were tried: the first three and the last changed next to nothing, the shorter line limit added 31 lines, 30 of them short pieces.

Feedback and findings: none.

## Unsure

- The game map leaves out the garden and everything north of the J-7 crossing. The data says players reach both, so they are shown (handoff `not-on-game-map`).
- The upper corridor ends open at I-3 with nothing behind it in the zone's data. The brief puts the exit z4f8 further east, at 333,96, in the middle of that corridor. How far to draw it past the exit is for the cartographer and reviewer.
- The four long stairs have no wall lines (handoff `stairs-no-lines`).
