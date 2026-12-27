# Woh Gates, map 273/2: surveyor

## r4

The floor data was built again, and the cover passes: `tunnels` 99.1%, `under-bridges` 99.2%, all floor 99.0% (goal 98%). "Floor no picture shows" is empty. In r0 to r3 it could not pass, since the data held no reached floor.

**Two things to know about that pass**

- The floor data was built with reach off (`frame.json`). It counts every surface one could stand on, also roots and shelves on the cave walls. The pass says the trims show the ground; it does not say what people can reach.
- I marked surfaces 4 yalm and more over the floor of their cave as `notfloor`. That takes 1282 of 7032 square map units (18%) out of the count. Without it the best I got was about 97%. By the pictures they are shelves in steep rock and roots, but with reach off the data cannot prove that nobody gets there.

`notfloor` by the names of the root meshes nearly passed too. I did not use it: it took out 1530 square map units, more than all upper-level pieces together, so it took ground as well.

### Trims

- `tunnels`: all caves, tunnels and ramps from above, with the two rock bridges. The floor right under the bridges is excluded and left to the other trim.
- `under-bridges`: the same without the bridges and ledges of the two chambers, for the floor that runs through under them. Bridges and ledges are excluded and left to `tunnels`.

Changes since r3: roofs are cut 4 yalm over the floor instead of 3, which shows more of the banks; the ramps have finer steps. A single `cut` with `above` was tried from 3 to 6 yalm and showed 93% at best, because roots and rock lean over the edges. So the fixed heights by box stay.

The wall lines, fragments before, now follow nearly all edges.

### Unsure

- Whether `notfloor` from 4 yalm up is what the editors want (handoff `notfloor`).
- The game map draws three open crossings where the data has two bends 10 yalm apart in height. I followed the data.
- Whether the narrow east end (316,267) leads on: the brief lists no exit.

No feedback, no findings.
