# Lebros Cavern, 63/10, round r0

- No feedback and no findings to answer.
- Drew the whole cave as natural ground: one floor on `floor-L0`, its outer wall in three lines between the three passages, and six rock masses inside it. The shape is that of the traced lines, with small nooks taken out; it has the same ways and loops as the game map.
- Level 1 in the brief is the rock floor over the flat plate at the lava. It is the same floor people walk on, so it is drawn once, on `floor-L0`.
- Left out on purpose: the straight traced lines (edges of the lava sheets) and the outlines of the lava pools, whose edges are the decorator's.
- Opened the three passages to map 63/8, which the game map draws closed, with 32 px of floor past each.
- Checks: `lint`, `reach` and `doors` are clean. `drops` lists 85 places without a line. The tallest groups are the rims of the lava pools; most of the others are slopes in the south-east ring and the west chamber, and rock at the foot of the cave wall.

## Unsure

- Whether the rims of the large lava pools should be ledges (W-05) and not pool edges (S-04). I took them as pool edges.
- Whether players can stand in the lava; the data has a plate there.
- The height tone is at its default. The north cave (40 yalm) and the west caves (60 yalm) hardly differ in colour from the hall (50 yalm).
