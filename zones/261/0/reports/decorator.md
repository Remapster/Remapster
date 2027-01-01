# Decorator, 261/0 Ceizak Battlegrounds, regeneration of 2026-12-31, r0

One shape changed: the giant tree. Everything else is as in the last run.

- F004 and ticket-2026-12-31, the giant tree (H-5): it is now `rm-tree-adoulin` in its own size, like the woods. The foot is at (963, 667), 6 px north of the point asked for. At (963, 673) the crown would hide about 22 px of the glade's north wall. Now it ends above the wall, and only about 10 px stay hidden, nearly all behind the trunk.
- ticket-2026-12-31, "Sih Gates" at the teleport (G-13): no name added. The brief marks the point as a place where people only arrive, and N-02 gives those none.
- ticket-2026-12-31, the floor: nothing of mine touches it.

`svgq.py labels` finds all 7 labels clear, and the banner covers nothing. `decor-check` lists only the two gate towers, which lie on the road's walls on purpose.

## The map

- Water: the Senroh Sea, along the coast and the three beaches, out to the edge of the map.
- Landmarks: the giant tree in the north clearing and the two gate towers on the road to Western Adoulin. The game map has neither.
- Labels: Yahse Hunting Grounds three times, Western Adoulin, Sih Gates twice, Senroh Sea.
- No stairs: the ways are natural ground, and no treads show in the texture.

## Unsure

- The giant tree cannot have its foot at the real trunk and also leave the north wall wholly free. That needs the foot near (949, 702), about 32 px away.
- The arrival mark at G-13 was set by hand. If people do leave from there, "Sih Gates" belongs beside it, small and pale.
- The ten single trees stay the plain `tree`: F004 and the ticket name only the giant tree, and the game map draws the single trees differently from the woods.
- The south-east end of the wood at (1080, 1315) has no trees, though the game map has some there: compose finds no room between the walls. A larger outline did not help, so the old one stays.
- Yahse Hunting Grounds stands three times (E-05: more than 160 px apart); the game map prints it once.
- Senroh Sea stands 36 px lower and 16 px farther right than water-names.json gives, to clear a grid line and the headland.
- The coast ends where the data ends. The sea beyond both ends has no line and only fades.
- The gate towers are drawn a little larger than true, so that they can be seen.
