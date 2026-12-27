# Survey of 270/1, Cirdas Caverns (r0)

## The trim

One trim, `caves`: every tunnel and chamber with the rock ceiling taken off. No walkable floor lies over other floor, so one is enough.

- A general cut, 3 yalms over the floor, takes off ceiling, roots and vines. It is in 8 boxes only so that it leaves out the ways to Woh Gates, Dho Gates, Moh Gates and Yorcia Weald. The data calls the floor there unreached, so the general cut took it away with the ceiling.
- Fixed cuts follow the slope of those four ways, and of the way down to Sih Gates.
- One fixed cut opens the dead end at (254, 288), which the general cut left closed.
- Nine `notfloor` boxes: the outer side of tunnel ceilings, which the data takes for bridges.

## Checks

- Cover passes: 99.0 % of the target, 98.2 % of all reached floor. "Floor no picture shows" is empty.
- Wall lines previewed with the default settings: 73 lines, clean along the tunnels. No tracing setting changed.
- Looked at: the whole map beside the game map, each way past an exit, the river, the dead end and samples of the bends.

## Feedback and findings

None in this round.

## Unsure

- That people climb the cliffs rests on the climbing markers and a hanging root at the first one, not on the data's paths (handoff `climb-woh-gates`, `climb-dho-gates`, `climbs-middle`, `cave-under-climb`).
- The river has no water in the data. That it is water rests on its bed, the watercraft marker and the game map (`river`).
- The line on the game map at (279, 233) is read as a rieve (`rieve-lines`).
- Four parts of the map are not on the game map (`not-on-game-map`). They are kept, since the data has them as reached floor.
- The whole-floor share is close to the limit of 98 %. What is missing is roots and ceiling that the data counts as floor, and thin strips of floor at the bends.
