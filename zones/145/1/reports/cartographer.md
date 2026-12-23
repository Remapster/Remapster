# Giddeus, map 145/1, round r1

## This round

- F003, fixed: the five tower hut rings now have the built wall line. Shapes and places are the same.
- The brief changed only by my own handoff notes. Nothing else in the drawing changed.

The rest of this report is from round r0, which had no remarks and no findings.

## What I drew

- One outline of the canyons, camps and tunnels. I computed it by script from the walkable floor and the height map, then simplified it. It is not a copy of the traced lines; where it follows one, it keeps that line's id. I compared it with the ground picture and looked at the preview.
- By hand: the two ledges across the camps, the pit and rock in the central camp, the stone bridge and its channel, five huts, the block in the south camp and the two pools.
- Exits to West Sarutabaruta and Balga's Dais, and three passages to 145/15, all open.

## Left out or changed on purpose

- The edge of the narrow shelf at the foot of most cliffs, about 3 yalm high. The wall stands for both.
- The straight lines where the terrain model ends.
- Channels in the north camps and small puddles: plain floor, as on the game map.
- The ways past the two exits, beyond where the game map stops.

## Unsure

- The two ledges cut their camps from wall to wall. The heights say about 3 yalm; the game map shows open ground.
- The tunnels follow the rule for covered ways (land colour, thin sides). The game map draws them like the canyon.
- Whether the shelf edge should be the wall instead of the cliff behind it.
- Whether the pit and the pool at (683,1498) should show water: the game map has none there.

## Checks

- lint: nothing found. Both exits and all three passages are reached.
- reach names six islands: the five huts and the block, which are closed on purpose.
- drops still lists places without a line: the shelf, hut posts and feet, and the slopes in the passages. I looked at the tallest, not at every one.
