# Report: review r0 of map 76/5, regeneration ticket #820

platform-stencil is followed: all five teleporter platforms have the stencil at the places and in the size it asks for, and the old drawing is gone.

One new finding, medium, for the decorator: the name Alzadaal Undersea Ruins stands twice beside each side hall, once from `labels.json` and once from compose (`exits.json`).

## Routes

- North hall (H-8) to the west teleporter, by the west corridor (H-8, G-8): open all the way; its zone name stands twice (raised).
- North hall (H-8) to the east teleporter, by the east corridor (H-8, I-8): open all the way; its zone name stands twice (raised).
- North hall (H-8) to the arena platform and its two teleporters (H-9), by the stairs: open all the way.
- Arena platform to the ring and jetty (H-9): the jetty ends over the pit, which reads as a drop with no way on.
- Arena platform to the south floor (H-9, H-10): the ledge closes the way. `stops.geojson` has an unseen wall along it that stops people both ways, so it needs no red arrow.

## Unsure of

- The south floor's lines. The data gives no way to it, but the game map has it in the floor colour. F-03 leaves that case to an editor: full lines, as now, or paler ones. Nobody has tried the ledge in the game.
- Whether the other maps of the zone name their teleporters the same way, as the handoff teleport-names asks: they are not in this sandbox.
- If the decorator takes its two names out, the ones left stand below the halls, not level with the teleporters. They are near enough for N-10, but the decorator's places read better. I do not know whether compose lets a label of the same id move its own.
- The ring round the pit has the floor's colour and can read as a walkway. The brief calls it one, so I raised nothing.
