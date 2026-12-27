# Review r0, map 35/1, The Garden of Ru'Hmet

All 60 cells were looked at. There is one finding, of severity low: the outer corners of the four sunken rooms are cut off, where the data and the game map let them stand out.

## What I am unsure of

- **Severity of the corners.** About 5 px of floor are missing at each tip. Nobody goes wrong because of it, so it is low, though it changes the rooms' outline from the game map's.
- **Tone of the two-level rooms.** Their floors lie at 0, 3 and 6 yalm and have nearly the same tone, as one step of tone is 15 yalm here. The style guide says a map with little height hardly changes colour, so this is no finding. The lines alone tell the levels apart; an editor may want more contrast.
- **Middle shaft.** The walkable data has a platform and a walkway from the south inside it, and the map draws both. In 3D the rails and ring are there, but the floor between them cannot be seen. The game map draws a plain ring.
- **End rooms of the tower arms.** The texture shows openings in their floor, while the walkable data covers them whole. They are drawn as plain floor, as on the game map.

## Left out, and rightly so in my view

- The second arm of each tower and the four square rooms beside the north descent: the game map draws them, the data has no floor there (F-04).
- The ledges 16 yalm up in the north and south halls: no way up is known, and they would hide the hall floor.

## What the tools list

- Lint: the 20 free ends are drop lines that end where a ramp begins; the 4 stubs are door jambs at (928, 1088) and (1120, 1088).
- Drops: the tall ones are in the trims gallery and below, which are not drawn. In the trim main, those without a line near them are 1 to 2 yalm: the low round seats in the four middle halls and the inner frames of the tower arms' end rooms, each about 2 yalm long or less.
- Reach, doors, labels, leaders and the decor's edges: nothing to raise.
