# Review r0 of 75/3

No findings. All 25 cells were looked at, against the game map, the texture map and the height map.

What the checks flag, and why it is fine:

- **Doors _23n, _23o, _23m, _23p, "no line"**: each lies 3 px beside its opening, because the thick wall at a doorway is drawn as one line. All four ways are open.
- **Drops with no line (up to 1.6 yalm)**: short pieces at the feet of columns along the walls, not ledges.
- **One island**: the map has no exit and no passage; its whole floor hangs together.

What I am unsure of:

- **Teleporters**: the six platforms are not drawn. The game map shows none, and the markers stand on them, so I raised nothing. An editor may want a small plinth there (L-03).
- **Height tone**: the halls at 0 and at 4 yalm have the same tone. That follows H-01 (a map with little height hardly changes colour); only the stairs show the climb.
- **Door openings**: they are 8 px in the drawing, but the square line ends of the wall class take 1.5 px on each side, so about 5 px show. That comes from the class, not from this map.
