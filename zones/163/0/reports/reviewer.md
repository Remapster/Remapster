# Review r0 of 163/0, Sacrificial Chamber

All 31 cells were looked at. Two new findings, both low: the title's second line (data) and the straight end of the south-east corridor (cartographer).

## Routes

- Exit to Temple of Uggalepih to the antechamber: D-8, E-8, E-7, F-7, F-6, F-5. Open all the way. The tunnel climbs about 11 yalms to the exit as a smooth slope, so no line across it is right.
- Antechamber to the chamber: G-5, H-5, I-5, J-5, K-6. Door _4j1 reads as a narrow open doorway. `svgq.py doors` calls it "wall through" because the door's box is wider than the floor between the rock piles; the heights show about the drawn 42 px.
- Round the chamber: K-5, L-6, L-7, K-7, J-7, J-6. Eight closed pillars, open ground between them and behind them.
- Chamber to the south-east end: L-7, L-8, M-8, L-9, M-9. A closed end without a name. Raised: its line is straight in a rock cave.

## Checks

- lint, reach, labels, leaders and decor-check are clean.
- Drops: those at 958,654, 964,552 and 986,554 are props and rock beside the door, outside the walls. Those at 530,994 and 448,1068 are banks beside the way at the exit. The three farther south lie behind the zone line, where nothing is drawn.
- No large piece of ground is out of reach. There is no red arrow, and none is needed.

## Unsure

- South-east end (1600, 1184): in 3D the corridor simply stops at an open edge. The data has no exit or floor behind it, so E-01 closes it. Whether players in the game see a wall there or are stopped earlier, the data does not tell.
- Title line "Map #1 - West Entrance": I have no zone.json, so I cannot tell whether it is meant.
- There is no game map, so landmarks and names could not be compared with one.
