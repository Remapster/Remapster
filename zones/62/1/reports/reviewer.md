# Review r0 of 62/1, Halvung

The map is complete, and all exits and passages can be reached. Five findings, all low: two for `compose` (floor tone), one for the `cartographer`, two for the `decorator`.

## What I am unsure of

- **Gold lava.** The six lava areas are gold shapes, as on the game map (L-01). M-04 says that lava stays ochre. I took the game map's fill as what counts and raised nothing; an editor may want to decide it.
- **The 21 small lava pools** have a rim and no fill, as the game map leaves them out. A player sees closed rims on the floor and is not told what they are.
- **Exit z1q8** has an arrow without a name of its own. The arrow stands beside its road, not at the road's end, because the lower tunnel lies right there. The game map does the same, so I accepted it.
- **The ends of the upper walks in the chasms** are lines across a narrow way (ledge-24, ledge-26, ledge-tf3514). They are the edges of the upper floor, and the way goes on below; at this width they can be read as walls.
- **The alcoves beside the bridge chamber** (J-8/d1, K-8/a4) are left out. In 3D, seen to the north, rock comes down to the lava there. I did not look at the southern one in 3D.

## The checks

- `reach`: all exits reachable; the 23 islands are lava pools with a handoff.
- `doors`: the 11 without a line are the hatches of hanging cages, which are furniture.
- `drops`: the ones I followed up are pipes overhead, rocks in the lava and the lava sheets under the rock, not edges beside a way. I did not check each of the 477 lines.
- `lint`: the 4 stubs are the short walls beside gates, as wide as they should be.
- `labels`, `leaders`, `decor-check`: nothing.
