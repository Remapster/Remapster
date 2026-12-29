# Ruhotz Silvermines, 93/10: cartographer, round r1

## This round
- **F003, fixed:** the two rock terraces in the bulges of the cavern wall, north and south, each have one ledge from wall to wall. Nothing else changed.

## Drawn
- One level of natural floor: the cavern, the round cave in the west and the tunnels. All walls are natural, as the ground is rock; the traced lines had the class for built walls.
- The traced lines are kept, simplified and fitted to the walkable floor. The gap in the east wall near (1120, 1032) is closed, so `wall-t917b3` is now part of `wall-t0d506`.
- The wall is open at all six passages. The short ways past them follow the tunnels of the neighbouring maps, as seen from above in 3D.
- Three rock pillars in the cavern, which the game map leaves out.

## Left out on purpose
- Lower banks, hoists, boulders, the rubble heap, the wooden stand and the shed: plain floor.
- The tone heights are as mapgen works them out.

## Unsure
- **Five passages the game map draws closed.** Only the east one, at (1152, 992), is open there. The brief and the style guide ask for an opening at each, so they are open. In 3D, a pile of rock blocks each of them (F001 asks the editors). Whether they ever clear during play is not in the data I have. An editor should decide.
- **The lower shelf in front of each terrace**, near (1050, 937) and (1062, 1046), has a second drop of up to about 2.4 yalm. It runs out into the slope and has no line, as F003 asks for one ledge.
- **The match with 93/18** is by the finding's description; that map is not in this folder.

## Checks
`svgq finish`: lint, reach and doors are OK; the two terrace tops are closed off by their ledges and marked as meant. The drops still listed are hoist frames, boulders, the lower shelves and the rock pile at (962, 928).
