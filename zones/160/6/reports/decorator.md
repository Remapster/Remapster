# Decorator, map 160/6 (Den of Rancor), r0

There were no remarks and no findings.

- The game map shows only the cave outline: no water, no landmark, no gold building and no printed name but the title. `decor.svg` therefore stays empty.
- **Water**: none. The data flags the dark bed in the north-east and six small hollows, but the game map shows plain ground and the texture pebbles.
- **Stairs**: none. The climb in the south tunnel is a ramp.
- **Label**: Cloister of Tides, from `exits.json`, on one line above the north end of the way. Its arrow now points north, as the tunnel does.

## Unsure

- Whether the dark bed should be water after all. The data's flag is the only sign for it.
- The rock mound at about (978, 1085) is left out: the data has walkable floor over it, and the game map does not draw it.
