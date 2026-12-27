# Review r0 of 205/4, Ifrit's Cauldron

One finding, medium, for the decorator: the two gold patches of the game map (G-10 and K-9) have paper inside and read as land outside the cave.

What I am unsure of:

- **What the two patches are.** The game map fills them with gold; the data has only a hollow about 3.5 yalms deep in the rock, and the 3D view shows nothing else there. The east one is paler than the southwest one, but I take both as the same thing. They have no name in the data or on the game map.
- **The other hollows in the chambers and tunnels.** They are 2 to 3 yalms deep in the drawn mesh, but the walkable floor runs over them and the game map shows none, so I accept that they have no line. `drops` lists their edges for that reason, and the shelves outside the walls for another: they are rock.
- **Tone.** The chambers lie about 4 yalms lower than the tunnels, yet all the floor has one tone. That is how mapgen sets it for a map with so little height, so it is no finding.

`doors` lists _5p4, which has no floor on this map: nothing to draw.
