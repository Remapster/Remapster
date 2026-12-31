# Report: review r1 of map 76/5, regeneration ticket #820

F002 is fixed: the name Alzadaal Undersea Ruins stands once beside each side hall. With the decorator's two names gone, compose moved its own up beside the halls (y about 1066). No new findings.

platform-stencil is still followed: all five teleporter platforms have the stencil at the places and in the size it asks for.

## Routes

- North hall (H-8) to the west teleporter, by the west corridor (H-8, G-8): open all the way; the zone name beside the hall is clear (F002 fixed).
- North hall (H-8) to the east teleporter, by the east corridor (H-8, I-8): open all the way; the zone name beside the hall is clear (F002 fixed).
- North hall (H-8) to the arena platform and its two teleporters (H-9), by the stairs: open all the way.
- Arena platform to the ring and jetty (H-9): the jetty ends over the pit, which reads as a drop with no way on.
- Arena platform to the south floor (H-9, H-10): the ledge closes the way. `stops.geojson` has an unseen wall along it that stops people both ways, so it needs no red arrow.

## Unsure of

- The south floor's lines. The data gives no way to it, but the game map has it in the floor colour. F-03 leaves that case to an editor: full lines, as now, or paler ones. Nobody has tried the ledge in the game.
- Whether the other maps of the zone name their teleporters the same way: they are not in this sandbox.
- The ring round the pit has the floor's colour and can read as a walkway. The brief calls it one, so I raised nothing.
- The decorator's handoff labels-empty still says the names stand at y 1112, below the halls. That was so in its preview; on the finished map they stand beside the halls.
