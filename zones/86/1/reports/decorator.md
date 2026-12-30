# Everbloom Hollow, map 86/1, r0

## Remarks

- **no-drop-arrows, done:** the red one-way arrow `ledge-1.one-way` at (1074, 1055) is taken out, and nothing takes its place. The ledge under it stays. This undoes what F001 of the last run asked for.

## The regeneration ticket

The ticket is about the look of the red arrows. This map now has none, so nothing in these files needed a change for it.

## The rest of the map, as before

No decor and no labels are left. The game map shows only the cave's walls and the ledge: no water, landmarks or names. There are no exits to other zones, and the two passages get no label (E-04).

- **Slopes:** the south-east tunnel and the way to the south-west passage are sand without steps, so no stairs are drawn (F-08).
- **Plants:** the grass and flowers in the texture are left out. The game map does not draw them, and a dungeon has no such stencils (L-09, T-06).

## Unsure

- **The wall on ledge-1:** it is known from the game's collision data, as the remark says; nobody has walked it in the game. `stops.geojson` is empty for this map, so it neither confirms nor contradicts the wall.
