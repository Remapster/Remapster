# Review r0 of map 70/4 (Chocobo Circuit)

The drawing needs no change. One low finding goes to the editors, for `data`.

## Unsure

- **The exit to Windurst Woods.** It rests on the game map's name and arrow and on the double door in the north alcove. The zone data lists no exit, so it has no link. Somebody with the zone data should confirm it.
- **The strip behind the counter.** It is drawn as plain floor that nobody can reach from the hall. The game map draws the same closed shape, and F-02 has the floor behind a counter as floor.

## Looked at and not raised

- **Nubs at the corridor's corners** (the decorator's handoff `corridor-wall-ends`). They show in the pictures at zoom 5 and faintly at zoom 1. All four corners are square at zoom 16, and the lines in `map.svg` do not run past them.
- **The octagon in the south-west alcove.** It is up to 0.4 yalm high, people can step onto it, and the game map does not draw it.
- **The door frames in the corridor.** They stand in by about 0.8 yalm on each side, which W-07 lets go.

lint, reach, doors, drops, labels, leaders and decor-check are clear. The two islands reach lists are meant: the data has no exit to start from, and the counter closes off the staff strip.
