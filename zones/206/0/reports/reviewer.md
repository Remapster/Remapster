# Review r1 of map 206/0, Qu'Bia Arena

The map now shows the right side of the exit: the corridor where people arrive and the round chamber. F001, F002 and F003 are fixed. F004, the reach data, stays open for the editors. Nothing new was raised.

## Routes

- From the arrival at (890, 1028) east to the round chamber, G-8 to L-8: open all the way, no line across. The two low steps and the platform read as floor to walk on.
- Round the platform inside the chamber, J-7 to M-9: the three pillars read as rock. Beside their tips the way goes over the platform's low edge, about 0.35 yalm.
- From the chamber west to Fei'Yin, J-8 to F-8: the way fades out, and arrow and name follow it.

## Checks

`svgq.py finish` lists 13 drops. All lie in the hall or at the gate, which are not drawn on purpose; they come from F004. Lint, reach, doors, labels and decor-check are clear. `reach` judges by the wrong floor (F004), so I checked the corridor and chamber by eye against the heights and, in r0, in the 3D view.

## Unsure

- There is no game map, and nobody tried this in the game. That the east side is the walked one rests on the arrival box, the direction of the zone line and the shut gate.
- The floor data has nothing for corridor and chamber, so unseen walls there cannot be ruled out until F004 is fixed.
- The ring and hexagons on the platform are the pattern of its floor. An editor may find them too much for a map without a game map.
