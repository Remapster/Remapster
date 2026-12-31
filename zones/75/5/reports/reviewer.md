# Review r0 of 75/5 (Bhaflau Remnants), for the regeneration ticket (#815)

The change the ticket is about is there: all five teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles where the remark platform-stencil puts them. The old squares and circles are gone, and nothing else that the last map had is missing.

One new finding, medium, for the decorator: "Alzadaal Undersea Ruins" stands twice at each side chamber. The decorator added the two names, and compose adds the same two from `exits.json`. The decorator's pair should go.

F001 to F004 still hold: the platforms are there, the low end is pale, the walkway is closed along its sides, and the shaft is a brown pit.

## Routes

The map has no drawn exits, so the walk starts at the arrival point in the south chamber.

- South chamber (H-9) to the west chamber (G-9), by the opening at (994,1184) and the west passage: clear. At its teleporter the zone's name stands twice (raised).
- South chamber (H-9) to the east chamber (I-9), by the opening at (1054,1184) and the east passage: clear. The name stands twice here too (same finding).
- South chamber (H-9) to the hall (H-8), by the door at (1024,1152), the stairs and the door at (1024,1088): clear.
- Hall (H-8) onto the walkway: clear. It ends over the pit, and its sides are closed.
- Hall (H-8) to the curved end (H-7): closed by the ledge, and the pale lines say that nobody gets there.

## Unsure, for the editors

- **Where the two names stand.** The pair from `exits.json` is one long line beside each passage, about 37 px from the platform. The decorator's pair, in two lines beside the chamber, reads a little better. I asked to keep the first, as mapgen places it. If you like the other place more, a remark can say so.
- **Does each side teleporter lead to Alzadaal?** The brief lists both so, set by hand and not exact. I cannot check it here, nor how the zone's other maps name theirs (Z-01).
- **Floor and pale lines in the curved end.** The game map gives this end its floor colour, and nobody gets there. For that case F-03 leaves the choice between pale and full lines to an editor. They are pale.
- **The unseen wall** along the ledge and the walkway comes from the simulated walker's data. As far as my files say, nobody has tried it in the game. If players can drop down after all, the lines need their full strength again and the ledge a red arrow (E-09).
