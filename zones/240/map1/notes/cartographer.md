# Port Windurst, cartographer, round 1

First run: no notes from people and no findings. The drawing is built by `scratch/build.py`.

## Done on purpose
- Streets, quays and piers follow the traced lines, simplified: nooks, fences, crates and the inner bumps of the Orastery's quay are gone.
- Cut: every traced tile border, the undersea feet of cliffs, and the low banks and rock mounds along the east street.
- The shores come from the height map, as the traced lines miss them.
- Land nobody walks (west cliff top, headlands, far shores, rocks, lighthouse island) has a shore line and no fill, like the game map.
- The two passages through the rock (F-6 to G-7, J-5 to K-5) are drawn as plain street. The game map draws them fainter.
- The four ships share one shape, turned and moved: they are the same model.
- The upper river bridge is a bar on floor-L1 with the banks hidden under it.

## Unsure
- The west cliff top counts as walkable in the data (23 to 26 yalm), but no way up is known. It has no floor fill.
- The agency's roof terrace is reached by a stair, but not drawn as an upper floor: it would cover both shops.
- The airship cabin (room 416) is drawn alone in the water. The game map leaves it out.
- The west shore stops at y 1472, as on the game map; the data go on to y 1728.
- `svgq finish` still lists drops (slopes inside land, ship holds, tile borders), islands (closed buildings, ships, rafts) and free ends at the cut river and shores.

# Round 2

- F002: fixed. The cliff line goes round behind the third warehouse, with the strip of ground drawn as floor. It is narrow: 4 to 13 px. Nothing else changed.
