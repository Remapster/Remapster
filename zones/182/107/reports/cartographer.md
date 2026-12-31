# Walk of Echoes, 182/107: cartographer, r0

There were no remarks and no findings to answer. This map has no game map, so shapes and positions come from the texture map, the height map and the walkable floor.

## Drawn
- One floor on level 0 and one closed rim, along the inner foot of the parapet. The parapet's ragged outer side is left out.
- The rim is built and straight along the paving, and natural at the four places where it has broken away to bare earth.
- A jagged wall line closes the broken walkways at F-9 and F-11.
- The eight-sided opening at H-8 to I-8 is an outline without a fill. The pond at J-8 is a closed edge without floor inside.

## Left out on purpose
- Lamp and pillar bases, corner braces of the pond, and the rock spikes at F-10 to G-10.
- Everything outside the parapet, and the flat floors far below.
- The lines in `stops.geojson` marked as drops: all but one tiny one follow those flat floors, and that one lies on the rim. The unseen walls on the rim are drawn; the two in the pond are not.
- The red face round the terrace at G-10 is its parapet: the rim line stands there.
- A natural floor colour on the bare earth. I tried it, and it looked like missing floor.

`svgq.py lint` finds nothing. `reach` reports one island, which is meant. The remaining drops in `measure.py drops` are bushes, lamp bases, the pond's statue, the spikes and the corner blocks.

## Unsure
- What one sees in the eight-sided opening in the game: sky or black.
- The conflux marker at (1260, 1032) lies in deep water. Its position was set by hand.
- Whether the editors want the bare earth in the natural colour after all.
