# Zhayolm Remnants, map 73/4: cartographer, round r1

**F003, fixed.** Each of the fourteen doorways is now one line with a gap of 8 px, in place of two walls with a neck. The line is the chamber's wall, and the corridor runs on to it, 5 to 6 px longer than in the data. Between hall and stairs the line is in the middle of the neck. Nothing else changed.

**Drawn.** Two halves, each with two large halls, a stair corridor, bent corridors and three chambers. All of it is laid floor with built walls on level 0, one group per area. There are no exits, rooms, bridges or pits.

**Changed on purpose against the traced lines and the game map**
- Doorways have their true width, 8 px; the game map draws them as wide as the corridor.
- Walls are straight: the feet of columns and the twelve recesses of blank doorways are left out.
- The south half is the north half turned by 180 degrees. It agrees with the traced lines to about 1 px, apart from the doorways.
- The south half is floor with walls, not a room behind door _21b as the brief's warning suggests; the game map draws it as open halls.

**Checks.** Lint is clean. The doors report says 'no line' at _21b and _21c: the gap for each is in the chamber's wall, 3 px from the door's own place in the old neck, and is open. Reach reports two islands: these are the two halves, and the handoff marks them as meant. The drops report lists 40 short drops: they stand at the feet of the columns in the halls and their corridors, and have no line. It also lists 18 more with a line just off.

**Unsure of**
- The floor's tone hardly shows that the end halls lie 4 yalms higher (north) and lower (south). I left the three heights as mapgen works them out.
