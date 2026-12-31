# Review r0 of map 206/0, Qu'Bia Arena

The map shows the wrong side of the exit. The hall it draws lies behind a shut gate, and nobody walks there. The corridor and round chamber where people arrive are missing.

## Routes

- From the arrival at (890, 1028) east to the round chamber, F-8 to M-8: not on the map. Raised for the cartographer; the 3D view shows the way open.
- From the arrival west to Fei'Yin, G-8 to F-8: the arrow points the other way. Raised for the decorator.
- From the north end of the hall to the gate, D-5 to F-8: reads well and has no gap, but nobody walks there. Part of the cartographer's finding.
- From the south end of the hall to the gate, D-11 to F-8: the same.

## Checks

`svgq.py finish`, `labels`, `leaders` and `decor-check` are clear. They judge by the same floor data as the drawing, so they cannot see this fault. The three drops `measure.py` lists elsewhere are the rock pillars of the missing chamber.

## Unsure

- There is no game map, and nobody tried this in the game. That the east side is the walked one rests on the arrival box, the direction of the zone line and the shut gate, which all agree.
- The floor data has nothing for corridor and chamber, so whether unseen walls stand there is not known.
- Whether the wall line of the chamber should follow the foot or the back of its sloping base is left to the cartographer.
- `reach` and the brief may go on contradicting a right drawing until the data is put right.
