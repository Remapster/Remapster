# Jugner Forest, 104/0, round r0

No remarks and no findings were open.

## What I did
- Outline of the forest and its hills: measured from the walkable floor and the steepness of the height map, simplified, then checked against the texture and the game map. The line runs at the foot of the rock, where walking ends.
- Most traced lines are not used: they follow the upper edge of the cut hills, the banks of the sunken trails (which can be walked over) or terrain outside the map. Where a traced line runs along a wall or ledge of mine, I kept its id.
- Rivers and lake: holes in the floor with a shore line, open at the crossings.
- Ledges: only where the data cannot be walked up.
- Four tunnels as covered ways, and the ways past all six exits.

## Moved or left out on purpose
- Crossings are drawn wider than they are; two logs side by side at 1176,1200 are drawn as one crossing.
- The straight end of the terrain at x 672, y 1057 to 1150, is drawn as an uneven natural edge.
- Banks of the sunken trails, the walkable part of the plateau rims, the wooden posts before Davoi and small round things in Spore Hollow have no lines.

## Unsure
- The north edge of the ground beyond the lake is partly placed by eye.
- The valley to King Ranperre's Tomb is closed by rocks in the data and open on the game map. I followed the data.
- The game map draws the plateau south-west of the outpost with a full rim; the data lets people walk over most of it.
- The exit direction of La Theine Plateau in exits.json looks wrong (0, should be 180).
- `reach` counts all exits as reachable, but the tomb exit is reached only from its own valley.
