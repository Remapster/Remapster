# Survey of 25/0, Misareaux Coast, round r0 of the regeneration

`trim.json` is unchanged: one trim, `field`. The ticket is about names on water and how far the sea is drawn, which are not decided by the trim. I checked what the trim shows of the sea and added three handoffs.

The cover passes: 99.87% of the reached floor shows. The preview gives 394 wall lines. Both are as in the last run.

## What is removed

- The large trees: their crowns hide ground people walk on.
- Everything more than 3 yalm over the floor: the rock over the tunnels, the roofs of two huts, high ground beside the floor.
- The rock arch at six tunnel mouths, by a cut at a fixed height. The top of each arch counts as walkable, so the general cut left it standing over the way below.

## The sea

- At four places round the beach and the south headland the cut takes away cliffs and bares the sea bed under them. The picture shows water where there is land. I left the trim as it is, since no walkable floor is affected and a new trim would move the ground under every later role. Handoff `sea-bed-under-cliffs` gives the places.
- The sea bed in the data ends in straight edges in the south-east, and there is none in the west. These are ends of the data, not shores (`sea-surface-data`).
- The rocks and trees west of the coast in the untrimmed picture hang high in the sky, and the cut removes them (`sky-rocks-removed`).

## Remarks and findings

None this round.

## Unsure

- `water-names.json` is not in this folder, so I could not compare its places with the sea in the data.
- I probed five of the pieces in the sky, not each one.
- The finished map is not in this folder either, so I did not see whether its sea keeps clear of the four places under the cliffs.
- From the last run, and not looked at again: much of the reached floor is higher ground round the valleys, which the game map does not draw as floor. The data says people reach it; it was not checked in the game.
- The hills nobody reaches are missing from the pictures, about 2100 square map units. The game map shows mountains there.
- The tops of the six arches, about 4 square map units each, show in no trim.
