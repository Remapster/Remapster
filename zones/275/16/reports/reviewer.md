# Review r0 of 275/16, Outer Ra'Kaznar [U1]

The map is complete and easy to read. Chambers, corridors and the hall sit on the data, all walls join, and both passages are open. One finding, low, for the cartographer: the four wall feet in the square hall.

## Checks

- lint, reach, doors, labels, leaders and decor-check: OK.
- drops lists 10 edges. Eight are the sides of the four wall feet (the finding). The other two are the blocks at (1036, 1152) and (1068, 1152): each hangs over a small base, about 3 yalms wide, so no line (W-08).

## What I am unsure of

- **The wall feet.** The game map draws a plain square, and walkable.geojson counts the floor under the feet as floor. In 3D they look solid. If the editors prefer the plain square, the finding can be accepted as it is.
- **One floor tone.** The west chambers are at -90, the east ones at -80 and the hall at -70 yalms, yet all floor has the same colour. That follows from mapgen's own minimum range (15 yalms to a step), and H-01 lets a map with little height hardly change colour, so I raised nothing. If the three heights should show, `mg tone` can set them.
- **The passage north** (door _7mp). In 3D a closed, ornate door fills the doorway, and the game map draws a wall. The way goes on behind it and the brief lists it as a passage, so open is right by the data; I could not see the door open.
