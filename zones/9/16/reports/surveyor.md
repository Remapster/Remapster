# Pso'Xja 9/16, round 1

## Layers
- `halls`: three square rooms, the corridors, and the walkway, bridge, ring platform and balcony of the round hall, all near height 0. Everything above 3 yalms is cut. The hall floor 16 yalms down is dropped: with the same paving, the walkway could not be told from it.
- `shaft-floor`: the floor of the round hall at -16. Everything above -10 is cut.

## Not floor
- Wall mouldings (4 to 6), ceiling ledges (14) and the ledge under the dome (18). No stair or ramp to them was seen; reach was judged from the pictures and data, not in the game.
- Collision sheets at -0.8 and 0.1 in the open air of the round hall, with nothing drawn on them.

## Cover
Passes: halls 0.981, shaft-floor 0.9995, whole floor 0.985.
- It passes only with the collision sheets marked notfloor. With them counted, halls is 0.822 (run 3).
- Leaving the deep floor in halls scored 0.9988 (run 2), but only because the cover counted the deep floor as showing the sheets above it.
- Most of what is left empty in halls is four corners of the 0.1 sheet around the ring platform.
- The shaft-floor target also takes in thin ledges of the lift frame (-5 to -8). The cut removes them; the cover counts them visible because of the floor below.

## Notes and findings
None this round.

## Unsure
- Whether the collision sheets can be stood on in the game.
- The game's map shows west, east and south groups of rooms and the way to Beaucedine Glacier; this map's data has none of them. Two exits in the east corridors (z09s, z09w) lead to Pso'Xja itself, so the groups may lie elsewhere in the zone. Not confirmed.
