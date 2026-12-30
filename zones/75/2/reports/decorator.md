# Decorator, map 75/2, round r0

No findings and no feedback were open for the decorator. `decor.svg` and `labels.json` are unchanged.

## The regeneration ticket (#323)

The curved ends of the two north halls are the cartographer's, and the new floorplan has them as ground nobody can reach: the outer wall shows at half opacity, the ledge at full strength. The decor has nothing there and needs nothing:

- **No red arrow** on either ledge. An unseen wall stops people along the whole edge both ways, and the ground is out of reach in the data. The earlier doubt about a drop is gone from the handoff.
- **No stairs**: the height map shows one straight drop of about 4.5 yalms, with no flight.

## On the map

- **Stairs**: five flights, each about 4 yalms high, in the west, east, ring west, ring east and south corridors.
- **Teleporters**: five, each a square with a disc. The game map does not draw them.
- **Plinths and column**: four plinths and a column in each of the four large halls, on those of the texture.
- **Water, names, exits**: none. The game map shows no water and no name, and the data has no exit to another zone.
- **Left out**: the other floor ornaments, pillars and posts, and the rocks and towers outside the windows. The game map draws none of them.

## Checked

The preview of the whole map beside the game map, and all of the decor over the texture. `decor-check` and `labels` report nothing. `reach` calls the whole map an island, because no exit leads out of it.

## Unsure

- Whether the plinths and the column have the shape, class and drawing layer of those on 75/1, which cannot be seen from here.
- In the preview, the last 4 px of each pale outer wall, where it meets the ledge (y 832 to 836), show at full strength. It is hardly visible at normal size, and not the decor's.
