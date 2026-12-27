# Review r1 of map 262/0, Foret de Hennetiel

F001, F002 and F003 are fixed. No new finding. F004 stays open and waits for the editors, so nothing is left for the roles.

Most changed cells differ only in the trees: compose filled the woods anew. The trees keep clear of floor, walls, arrows and names.

## What I am unsure of

- **F004, the landings.** The style guide (S-04) says the shore beside the floor is a wall, yet the cartographer drew it lighter at the landings on purpose. In the finished map it is as dark as a wall. The game map leaves the paths open there. The editors should decide.
- **The five crossings.** That people wade across at doors _7a0 to _7aj comes from the roles' notes. The walkable data has no floor in the river there, so I could not confirm it.
- **The pit in the sand clearing.** No floor is known below it, so it is a pit. It could also be the mouth of a closed tunnel.
- **The green land between the paths.** The data counts it as walkable, the map leaves it as paper, as the game map does. Nobody has proved that no way leads up.
- **"Sih Gates" of exit z7a2.** The name stands on the river, and its arrow points past a spit of land, not quite at the name. I accepted it: the land near the exit is too narrow for the name.
- **Zoldeff River.** Its name stands far from the river with a leader, as on the game map and at the given place. I accepted it.

## What the checks list and I did not raise

- `reach`: three exits and four lands are not joined, because rivers part them.
- `lint`: all twelve loose ends are river banks or coast that the decorator carries on, wall-91 now too.
- `doors`: the doors stand in the rivers or on open ground; this map has no rooms.
- `labels`: the two exit names on water are the ones accepted above and at the west coast.
- `drops`: I did not go through the whole list. Most seen are the banks inside the land left as paper.
