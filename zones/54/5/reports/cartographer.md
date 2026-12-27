# Cartographer, 54/5, r0

No remarks and no findings were open.

## Drawn
- Two parts of cave with natural walls: the west caves and the east caves. Shapes follow the height map; small nooks are smoothed.
- Four passages to 54/10, open, each with a short way beyond of 32 to 36 px. Three have a door, and the fourth, at (1024, 864), has none.
- Doors _1il, _1im and _1ib narrow the way to their true width.
- Five rock pillars in the floor, which the game map leaves out. The surveyor's lines missed two of them.
- Five wooden platforms with ramps, as laid floor with straight ledges.
- Room 582, the six cells, as two outlines, open at their six doors.
- In the east chamber, the rock and the ledge south of it.

## Left out or changed on purpose
- The east caves are floor with walls, not a room as the brief's warning suggests: people walk through, and the game map draws them open.
- The cells' outline is also open at the ramp, because the deck above has the same outline.
- The partitions between the cells, the storerooms under three platforms, crates and barrels are left out.
- The drops still listed by `svgq.py finish` were read from its list, not looked at one by one. By place and size, they are crates, barrels and low floor edges under the platforms.

## Unsure
- The three platforms with no reached floor in the data: I drew them like the other two.
- One line for both the deck and the cells below it. The gaps are only 3 px wide.
- Whether the rock's top in the east chamber can be reached. The data counts it as walkable.
