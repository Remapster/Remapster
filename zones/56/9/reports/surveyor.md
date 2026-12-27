# Survey of 56/9, Periqia, r0

## Trims
- `caves`: the whole map. All that stands more than 3 yalms over the floor is cut: the cave ceilings. The two rope bridges and the storehouse decks stay.
- `under-decks`: the same map, also without the storehouse decks (cut at 18.6) and the two rope bridges, for the floor below them.
- Not floor: ledges and column tops above 23.5, and the tops of three tall rocks at 22. Nobody gets there.
- `waist_yalm` is 2 in both: the outlines of the halls come out more complete, with fewer loose ends in `caves`.

## Cover
Passes: `caves` 98.7 %, `under-decks` 98.5 %, the whole floor 98.5 %. No place of 20 square map units or more stays unseen.
What is still hidden lies mostly inside and under rocks, such as the rock piers of the bridges.

## Feedback and findings
None this round.

## Unsure
- The edges of the high banks in both halls have few wall lines. Other values of `waist_yalm`, `cliff_run_yalm`, `ignore_objects_sq_yalm` and `city_deepest_line_yalm` did not bring them. The cartographer must draw them from the heights (handoff `high-banks`).
- Whether people can get into the space under the storehouse decks: it is behind bars, but the data counts it as reached. It is shown.
- The brief says the game map has no water in the pools. The data has water at -1 there, and the game map a darker shape. The decorator should look at both.
