# Beaucidine Glacier, map 1: decorator, round 1

No notes and no findings to answer.

## Drawn
- The Sea of Shumeyo with its coast, and the three pools in the pits.
- The six Pso'Xja towers, and the two fangs of the Fei'Yin gate.
- The exit labels, and the sea's name. The game's map prints no other names.

## Unsure of
- Every Pso'Xja and Fei'Yin label says (Map #1). The data has not resolved the arrival maps; the number is a default.
- The game's map spells the zone "Beaucedine"; the data here says "Beaucidine".
- The east tower's label lies over the sea. The nearest free paper is about 300 px away.
- The sea is pale along the coast where no floor touches it. That is compose's fade.
- The sea's name comes out in the plain water lettering, tighter than the game's map prints it.
- The coast north of y 866 and south of y 1318 follows the game's map: the terrain model ends before it.

## Tools
- `xi` stops with an error for the picture types `texture`, `steps`, `walkable` and `texture-overlay` on this map: its texture map is in tiles, and the source line looks for one whole file. `scratch/xitex.py` works round it.

## Round 2
- F001, F002: short arrows at the stairways of the middle and southwest towers, with leaders to the labels.
- F003: both coast lines now end on the cliff's corners.
