# Report, cartographer, 192/4, r0

There was no feedback and there were no findings.

Drawn: the hall with its four pillars, the two north chambers, the side corridors with eight cells, the teleporter platform, the way down to Toraimarai Canal, and a short way past each of the two south passages to map 192/3. All walls are built and ruled straight; the half pillars and mouldings along them are left out.

On purpose:
- Cell and corridor share one wall line. The data has about 4 px between them, too little for two lines.
- The strokes the traced lines put across the south passages and the way down are gone.
- The way down has solid walls, also past the exit (`data-covered="no"`): it is the same walled corridor before and after the zone line.
- The hall pillars and the platform's ledge are drawn, though the game map has neither: pillars about 6 yalm wide, a drop of about 2 yalm.

The checks still name, and why it stays:
- doors `_5cj` and `_5ck`: they lie inside the north-east cell, one a lid at 6 yalm, so no wall is there to open.
- three drops along the way past the exit: its walls, which compose adds.
- two short strokes at (986, 784) and (998, 784): the sides of the door `_5c9`.

Unsure:
- The floor past the zone line z5cc, about 125 px long, is drawn to its end at (1088, 608) as the way past the exit. A shorter piece would do under E-02, but would leave out floor the data has.
- The cells are floor with walls. If an editor sees them as rooms (R-01), they need outlines in `interiors`.
- The door `_5c9` shows about 8 px wide on the finished map, its true width is 6.4. On whole px the next step is about 3 px, which looked shut.
