# Decorator report, 104/0, round r0

There were no remarks and no findings.

## Drawn
- Water: Lake Mechieume with its islet, the river and both arms, Maiden's Spring and the eastern pond.
- Landmark: the outpost house, gold.
- Decorations: the trail with its eastern branch, 77 trees, 2 mountains and 36 hills on the closed rock, 3 rocks beside the lake.
- Labels: 6 exits and 6 names. The label and leader checks are clear. `decor-check` names only the outpost house, which lies on its own wall on purpose.

## Unsure
- **trees-fewer**: About 80 trees stand where the game map draws about 135. The stencil is larger than the game map's tree, so in narrow places some are moved by up to 56 px or left out: north of the lake, the way to Batallia Downs, the south valleys. They are drawn at 90 % of their size.
- **trail-from-texture**: The trail follows the dark road in the texture, which lies up to about 20 px off the game map's trail. It stops at the river crossing, which stays plain floor.
- **lake-rocks-drawn**: One rock stencil lies on each of the three rows of fallen rocks beside the lake, over the wall line, to show what closes the land. The game map draws none.
- **outpost-gold**: The outpost house is filled gold because the game map fills it (in red). It lies exactly on wall-900 on purpose. The watchtower is left out: the game map does not draw it.
- **exits-not-on-game-map**: King Ranperre's Tomb and Davoi are exits in the data that the game map does not name. The game map prints Carpenters' Landing; the label keeps the data's spelling, Carpenter's Landing.
- **labels-moved**: Lake Mechieume and Maiden's Spring stand beside their water without a leader, after the world guide; the game map prints them further out, with one. Spore Hollow is moved right, off the walls. Outpost is one type smaller than a place.
- **faint-lines-north-shore**: Faint straight lines in the shading cross the land north of the lake. They come from compose, not from the decor.
- **south tunnel**: no label, as its use is unknown.
