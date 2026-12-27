# Survey of 28/1, Sacrarium, r0

**Trims.** One, `halls`: every walkable floor lies on one level, and none lies over another. One operation, a `cut` 3 yalms over the floor, takes the ceilings off the corridors and halls. No `scenery`, `notfloor` or `exclude`.

**Cover.** Passes: 99.99% visible. "Floor no picture shows" lists nothing.

**Remarks and findings.** None this round.

**Wall lines.** Default settings kept. The walls beside the stairs have no line. I tried `waist_yalm`, `reach_yalm`, `city_deepest_line_yalm`, `city_shortest_line_yalm`, `tracers` and cuts at 1.5 to 5 yalms: no try gave a reason to change the defaults. The cartographer has to draw them (handoff `stair-walls`).

**Shapes of the game map removed.** None. The partitions inside the six halls are cut at 3 yalms and hardly show in the picture; the game map does not draw them either (`hall-partitions`).

**Unsure of**
- Whether the partitions and inner parts of the halls should be drawn: the game map shows six plain squares, the data a maze. The editors or the reviewer may want to say.
- The stair walls: I looked in 3D at the flight by (160,215) only, and take the others to be alike.
- Where the ladder in the side chamber at (206,288) leads (`ladder-shaft`): the data has no floor or passage at its foot.
- Whether the floor behind the rubble and behind the south door is to be drawn: nobody reaches it, and the game map leaves it out (`rubble`, `closed-door-south`).
