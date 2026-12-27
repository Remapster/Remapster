# Surveyor, map 177/5 Ve'Lugannon Palace, r0

One trim, `basement`: the whole map is one floor, a stairway from the passage to 177/1 down to corridors, three round halls and four cells at -16.

- `cut` above 2: takes the ceilings and the rock walls where they lean in over the edge of the floor. At 3 the corridors kept red strips along both sides (94.5% visible).
- `notfloor` from -14 to 0, south of the stairway: the data counts bulges of the rock walls and the lintels over the cell doors as floor. They are 2 yalm and more over the only floor there. This takes 320 square map units out of the count. Without it the same cut does not pass (95.7%), because those bulges are counted.

Cover: passed, 99.2% visible; no place of 20 square map units or more is missing. The depth picture shows no floor cut open. What is still hidden are thin strips along the walls of the stairway.

Remarks and findings: none.

## Unsure

- On the stairway the floor slab runs on behind the rock at the passage, in the middle and at the foot. The wall lines there follow the slab, up to 2 map units too far out. I measured the true edges for the cartographer (`stairs-true-walls`) and did not trim for it.
- The `notfloor` is a large share of the count (7%). I checked it by the pictures and at sample points, not patch by patch.
- Whether the pillars in the round halls should be drawn. The game map leaves them out.
- Whether the four cells are rooms or plain floor: they have doors, but the data does not keep them apart.
