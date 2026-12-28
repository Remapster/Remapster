# Report: 58/101, r0

This run is for a regeneration ticket (title.json changed on master). There were no findings, and no feedback for the surveyor.

## Trims

- `cabins`: the whole deck with everything over 4.8 yalm removed. Its operations and tracing are as they were. New: its target leaves out the floor under the three stacks of crates (`exclude`).
- `under-crates` (new): the same deck without the three stacks of crates and their ropes, for the floor under them.

## Why there is a second trim

The trim as it came did not pass the cover: 94.88%, where 98% is needed. Nearly all the hidden floor lay under the crates. They are solid and nobody can stand there, but the style guide counts floor under a thing as floor, so it was not marked as not floor. Removing the crates from `cabins` would have cost their outlines, which people walk round. Now `cabins` has 99.82%, `under-crates` 100% and all floor 99.83%. The preview of `cabins` has the same count and length of wall lines as before (40 lines, 6134 px).

## Floor no picture shows

What the cover still lists as reached is the tops of crates and the upper sides of beams, all marked as not floor before this run. The nine patches nobody reaches are small (363.5 square map units in all); not each was looked at in 3D.

## Unsure

- Whether the game ever takes the crates away. The data has doors _1mu to _1my where they stand. If it does, that floor can be walked on.
- Why the trim, a copy of the original's, does not pass here. The original (220/101) was not at hand to compare.
- The remark shut-door is the cartographer's. The trims were not changed for it.
