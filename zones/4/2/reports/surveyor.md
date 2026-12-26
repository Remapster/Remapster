# Bibiki Bay, map 4/2 (Purgonorgo Isle): survey, r0

One trim, `island`. All floor is on one level and no floor lies over other floor.

## What is removed, and why
- Everything more than 3 yalms over the floor: the rock plateau over the caves that join the hollows, and the palms over the beaches.
- The cloth arch over the end of the pier.
- The ferry off the pier is marked as scenery. Only its deck is in the walking data; no model of it is drawn.

## What is kept
- Mt. Tokopekko and the hill south of it, which the game map draws.
- Sea stacks and boulders, which the cut left hollow.

## Wall lines
`reach_yalm` is 4 instead of 2. The cave walls stand back from the floor, and the default left many gaps. In the box round the island (192 212 312 356) it gave 68 lines instead of 118 and 121 loose ends instead of 220. `waist_yalm` 0.6 also closed gaps, but cut across corners.

## Cover
99.75 % of the target is visible; the cover passes. What stays hidden are narrow strips under the foot of the walls. "Floor no picture shows" lists one place, the ferry deck.

## Remarks and findings
None this round.

## Unsure
- That the deck off the pier is the ferry is read from its shape, the ferry marker and the door beside it.
- Whether the caves should be drawn as covered ways or as open ground is for the cartographer and the editors: the game map leaves them out (handoff `covered-paths`). The positions given there are read off the pictures.
- The game map could not be lined up with the data by measurement. By eye its hollows sit close to the true ones.
- Some small rocks in the sea are still hollow in the pictures.
