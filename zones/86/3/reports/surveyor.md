# Surveyor's report, 86/3 Everbloom Hollow, round r0

## The trim

One trim, `cave`: the map is one cave with four tunnels, on one floor.

| operation | what | why |
|---|---|---|
| cut, above 3 | the ceiling and the upper walls | untrimmed, the ceiling hides the whole floor |
| drop 0:7572 | a boulder in the middle of the cave, (261.5, 259.5) to (266, 266) | the floor goes on under it, and the game map does not draw it |

The cover passes: 99.2 % of the floor is visible, and "Floor no picture shows" is empty. What is still hidden are thin strips along the walls.

The data takes the top of that boulder for a floor of level 1 (piece P2), and the brief asks for a bar across the cave there. It is no bridge. The handoff says so.

I tried `notfloor` on the boulder and took it back: it also took out the floor round its foot and left a hole in the counted floor.

The wall lines keep the default settings. Five other values were tried; none was better on the whole. A `waist_yalm` of 2 closed one gap in the west wall, but drew lines across passages.

## Remarks and findings

None in this round.

## Unsure

- The boulder: it is really there, and people walk round or over it. I went by the game map, which leaves it out. If the editors want it, remove the drop.
- The two holes in the west wall, at about (250, 261.7) and (250, 265.6): the data counts some floor in them, but they lead nowhere. I left them in the picture and suggest closing the wall across them. The game map has a small point at the upper one only.
- The rock leaning on the west wall at (261, 250.5) makes a notch in the wall line that the game map does not have.
- The four passages: a rock slab stands across each of them in the geometry, and the game map draws the ends closed. The brief lists them as doors to the other maps, so I take the slabs for shut doors and suggest open ends. I could not check that they open. The trim leaves the slabs in: they hide only a thin strip of floor.
