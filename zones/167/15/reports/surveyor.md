# Survey of 167/15, Bostaunieux Oubliette, r0

One trim, `dungeon`: the map is one storey under ceilings, with no floor over other floor.

- `cut` 2.5 yalm over the floor: takes the ceilings off corridors, stairs and cells.
- `notfloor` for heights 25.6 to 34 south of v 198.5: the data counts tops of door frames and masonry as floor (124 m.u.²). They lie over the corridor floor at 24.0, and they held the cut too high in the cell doorways. With this op the doorways are open.

Cover: passes. 99.99 % of the target and 99.86 % of all floor are visible; no patch of 20 m.u.² or more is missing. The cover lists 100 m.u.² of unreached floor since the `notfloor`: in the cover picture it is thin strips along the walls, joined to the floor before only over the wall tops. Corridors, cells and stairs still count as reached.

Wall lines: defaults kept. Six settings were tried; five changed nothing, and `city_shortest_line_yalm` 2.5 added mostly short loose pieces.

Remarks and findings: none this round.

Unsure of:

- The walls of both stairways and parts of the cells have no line in the preview (handoff `stairway-walls`, `cell-walls`).
- The floor goes on past the exit to v 160, further than the game map draws it (`north-stairway`).
- Where the trap door leads: the data of this map has nothing under it.
