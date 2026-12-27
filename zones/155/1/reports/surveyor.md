# Survey of 155/1, Castle Zvahl Keep [S], round r0

There was no feedback and there are no findings.

## Trims

- `keep`: the original's trim, a cut 3 yalms over the floor, with one operation added (below). 99.5% of its target is visible.
- `gallery`: unchanged. The strip 16 yalms up on the hall's east wall. 100% visible.

The cover passes: 98.2% of all reached floor is visible, and no patch of 20 square map units or more is missing. With the original's trims it failed at 97.8%.

## The change

The nine new cages hang from the ceilings of the room blocks, and their tops counted as floor. I added a `notfloor` for them, because they are ornament that nobody reaches. This takes 14.8 square map units out of the count and no floor of the rooms.

## What differs from the original

- Places 1 to 4: hanging cages, and in 1 and 2 also stacks of crates and jars on the floor. No room or way changes shape.
- Place 5: a barred gate in the corridor, at the door `_mbu`. The floor runs through.

## Unsure

- Whether the gate in place 5 opens in play. The brief lists it as a door, so I treat it as an opening.
- The corridor east of the gate has no traced wall lines. The settings I tried (`reach_yalm`, `waist_yalm`, `city_deepest_line_yalm`, `city_shortest_line_yalm`, `cliff_drop_yalm`) gave none there, so tracing stays at its defaults. The original's trace is not in this folder, so I could not see if it has the same gap.
- The exit is placed in the middle of the corridor, while the floor goes on past it.
- The cover of all floor is close to the limit of 98%. Most of what is left out is tops of stands, lamps, crates and corridor ledges on level 1 that no trim targets.
