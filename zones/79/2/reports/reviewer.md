# Review r0 of map 79/2, Caedarva Mire

All 108 cells were looked at. Five findings, all low: nothing on the map leads a player wrong.

## What I am unsure of

- **The three one-way drops** (F-6, F-7, G-9). The heights fit: the ground falls 2 to 5 yalms within a few px. No source says that nobody can walk back up. If people can, the red arrows are wrong, and the exits z27e and z27g are reachable from everywhere. Somebody should try it in the game.
- **The ground south of the basin in G-10.** The data has walkable floor there down to y 1344, below a bank of about 3 yalms. It is left out. I agree, as it ends in a straight data edge, has no exit and is not on the game map. If people can drop down there, it is missing floor.
- **The tunnel behind door _273** (I-9) fades out without a name. The data lists no exit there. It is probably the way into an assault area.
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess, and I cannot check them.
- **Islet lines.** S-02 asks for half opacity on islets only the game map has; S-04 has every coast look like a wall. I asked for half opacity on the small islets only. Where an islet ends and an island begins is for the editors to say.

## What the checks print, and why it is no finding

- reach: z27e and z27g not reachable: follows from the one-way drops.
- doors: _273, _278 and _279 "wall through" are the dashed sides of the covered ways, the mouths are open. _271 is a gate in an open way. _274 and _275 lie in the ground.
- lint: the loose ends at x 1984 are coasts that run out at the frame; those looked at inside the basins are ledges that end in the open.
- labels: the names "over water" have no room on the land, or name the islands as a whole.
- drops: I measured the ledges and looked at the basins in the height map, but did not go through all 839 lines the tool prints. Most of the tallest are at tunnel sides and banks that have a line close by.
