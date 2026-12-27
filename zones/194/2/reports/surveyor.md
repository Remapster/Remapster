# Survey of 194/2, Outer Horutoto Ruins (Lilac Tower), r0

## The trim

One trim, `halls`. The tower has one storey of floor, at three heights joined by stairs: 0 in the wings, 8 in the middle chamber, 16 in the entrance hall.

- `cut` 3 over the floor: ceilings, vaults and lintels.
- The six machine platforms (2.5 high, with steps) stay and are part of the target. The ground sealed inside their stone is `notfloor`.
- Cornices on the walls and pillars, the tops of the machines and the flanks of the dome in the round chamber are `notfloor`. Each box starts above the walkable floor of its area.

Cover passes: 99.6% of the target, 99.2% of the whole floor. No patch of floor is missing from the picture. The cover also counts 96 square map units of "unreached floor"; that figure follows the `notfloor` operations, and `extract floor` finds no floor that nobody reaches.

## Wall lines

The defaults stay. The sloping parts of the three stair corridors get no side lines. Changes to waist_yalm, reach_yalm, gap_yalm, ray_spacing_yalm, city_shortest_line_yalm and city_deepest_line_yalm did not bring them, nor did marking the cornices there as not floor. Their positions are in the handoff `stair-corridors-no-lines`.

## Remarks and findings

There were none in this round.

## Unsure

- The platform interiors count as `notfloor` because they are sealed in solid stone. Without that the whole floor fails the cover (96.6%).
- The north part, up to the round chamber, is not on the game map. It is shown because the data has it as walkable floor behind door _5e0.
- The south stairs and the cross hall go on past the exit. How much of it to draw is open.
- Door _neo in the north wall of the middle chamber: the data shows no floor of this map behind it. Its use is not known.
