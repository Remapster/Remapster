# Decorator, map 255/0, round r0

- No feedback and no findings to answer. The map has no game map, so shapes and places come from the texture map, the height map and the 3D views.
- **Decorations**: 17 crystals (`rm-crystal`) in the south, for the larger crystals there. They show why nobody goes on past wall-1. Ten are moved by up to about 20 px to stay clear of the walls.
- **Nothing else drawn**: there is no water, stair, drop to jump down or building. The white bands are a flat floor pattern.
- **Labels**: none. No file names a place inside, and the arena has no exit.

## Unsure

- The lattice that closes the south has no stencil, so only wall-1 stands for it.
- The white floor bands could be drawn as thin lines if the editors want more in the empty north half.
- `mg compose` lists the zone's maps as 255/0 "Entrance" and 255/101 "Arena". The brief calls 255/0 a closed arena without exits. Somebody who sees both maps should check that this is right.
