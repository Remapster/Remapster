# Surveyor's report, map 200/1, Garlaige Citadel, r0

One trim, `halls`, shows the whole map: no walkable floor lies over other floor here.

| operation | why |
|---|---|
| cut, 3 yalm over the floor | takes the ceilings off |
| cut at height 2.5 over the cells | takes off the lintels that covered the doorways between cells and corridors |
| two notfloor | the beam over the east gate and the top of a doorway arch; nobody can get up there |

The cover passes: 99.3% of the target and 99.2% of all floor show. No patch of 20 square map units or more is missing.

No remarks and no findings came with this round.

## Wall lines

The preview gives 68 lines. They break off along stairs, at some pilasters and at the holes. Four other settings were tried: three changed nothing, and shorter lines only added loose ends. The defaults stay. Handoff `line-gaps` tells the cartographer.

## Unsure

- The holes in the corridor floors are real, but the game map does not draw them. Whether the finished map should is for the editors or the reviewer (handoff `holes`).
- The game map lets the low corridor fade into the upper one at (232, 228). In the data they are about 9 yalm apart in height and do not join (handoff `passage-16`).
- Four doorways between neighbouring cells are open in the data, and the game map draws a wall there (handoff `cell-doorways`).
