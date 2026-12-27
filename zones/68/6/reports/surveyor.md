# Aydeewa Subterrane, map 68/6: survey, round r0

One trim, `tunnel`: a single cave tunnel under a rock ceiling, with no floor over other floor.

## What is removed

- `cut` 3 yalm over the floor: the rock ceiling. Floor and ceiling are one object, so nothing could be dropped by name.
- `cut` at -32 yalm over the pool in the north chamber: the first cut left ceiling standing over its north-east side, as only water lies under it.
- 10 `notfloor` boxes: the back of the ceiling, which the data counts as floor (levels 1 and 2 of the brief). It takes ten because the tunnel climbs from -37 to -1 yalm; each box begins above the walked floor of its stretch.

## Result

The cover passes: 99.7 % of the target, 99.4 % of the whole floor. No floor is missing from the picture. What is still hidden are slivers under leaning walls. The unreached floor in the cover is the bed of the pool.

The wall lines keep the default settings. Ten other settings were tried; none brought the ledge at the fork, so its position is in the handoff (`fork-ledge`), and so are the shore and east wall of the pool (`pool`).

## Remarks and findings

None on this map.

## Unsure

- The ledge at the fork: from the heights it can only be passed downwards, from the side of 68/7. This was measured, not seen in the game.
- The way past the exit: the data has much more floor there than the game map draws. It stays in the trim; how much of it is drawn is for the cartographer.
- The pool: the brief finds water, `mg extract water` does not. The game map shows water, so the handoff calls it water.
