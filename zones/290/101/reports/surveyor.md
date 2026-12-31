# Survey of 290/101, Desuetia - Empyreal Paradox, r0 to r2

## Result

**The cover does not pass, and no trim can make it pass.** The trim is unchanged from the original's (255/101): one trim, `arena`, with no operations.

## Why the cover fails

- The arena floor exists only in the collision data. No mesh is drawn there, even with nothing removed: probes at the centre and across the floor say "nothing drawn".
- The cover sets such "bare" floor aside. Here that is the whole target (44566.9 of 44566.9 square map units), so visible and hidden are both 0 and the result is `passed: False`.
- mg suggests a `scenery` operation over the arena. I did not use it: it takes the only walkable floor of the map out of the count, and that is real floor.

A person has to accept the gate for this map, or the check has to treat a map whose floor is all bare in another way.

## The trim

`arena`: the round arena, one flat floor at 0.02 yalm. Nothing lies over it, so nothing is removed. The floating rocks round it hide no floor.

## Wall lines

The preview gives one line, on a floating rock at the lower left. It gives none for the rim, as the rim has no mesh. I changed no tracing setting, since there is nothing at the rim to trace. The rim has to come from the edge of the floor data, or stay as the original has it.

## Remarks and findings

None in this round. There is no game map to compare with, and the brief lists no difference from the original.

## Unsure of

- How the original got past this gate: my folder does not say.
- Whether the notches and straight pieces in the edge of the floor data are real. I take them for coarse data.
- What players see as the floor: I found no mesh for it in this zone's geometry, also with the whole zone shown. It may be an effect that this data does not hold.

## Round r1

The cover was sent back with the same failure as in r0, with no finding, remark or changed input. The trim is unchanged, as there is nothing in it to fix.

I tried mg's suggested `scenery` operation on a copy (`scratch/trim-scenery-test.json`), not in `out/`. The cover still fails: the target drops to 0.0 square map units, and 0 of 0 counts as 0.000. So neither the honest trim nor that operation passes. Another round with me will give the same result; the check or its goal has to be decided outside the trim.

## Round r2

Sent back with the same failure; no input, finding or remark changed. I ran the cover again with the same result. The trim is unchanged: see r1 for why no trim can pass.
