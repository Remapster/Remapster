# Ruhotz Silvermines, 93/10: cartographer, round r0

There were no remarks and no findings.

## Drawn
- One level of natural floor: the cavern, the round cave in the west and the tunnels. All walls are natural, as the ground is rock; the traced lines had the class for built walls.
- The traced lines are kept, simplified and fitted to the walkable floor. The gap in the east wall near (1120, 1032) is closed, so `wall-t917b3` is now part of `wall-t0d506`.
- The wall is open at all six passages. The short ways past them follow the tunnels of the neighbouring maps, as seen from above in 3D.
- Three rock pillars in the cavern, which the game map leaves out.

## Left out on purpose
- Banks, hoists, boulders, the rubble heap, the wooden stand and the shed: plain floor.
- The tone heights are as mapgen works them out.

## Unsure
- **Five passages the game map draws closed.** Only the east one, at (1152, 992), is open there. The brief and the style guide ask for an opening at each, so they are open. In 3D, piles of rock block at least three of them, (960, 928), (1024, 1120) and (1184, 1152). Whether they ever clear during play is not in the data I have. An editor should decide.
- **The banks.** They are mostly 1 to 2 yalm high, with a few short drops just over the climb. The walkable floor runs across them, so they have no ledge.

## Checks
`svgq finish`: lint, reach and doors are OK. Drops lists 20 without a line, none longer than 7 yalm: hoist frames, boulders, folds of the banks and the rock pile at (962, 928).
