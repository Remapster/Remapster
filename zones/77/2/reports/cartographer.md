# Nyzul Isle, map 77/2: cartographer, round r0

There is no feedback, no finding and no game map for this map. Shapes and positions come from the texture and height maps, the floor data and the 3D view.

## Drawn
- 21 square rooms, 5 straight corridors, 8 corner corridors and the two big halls. Equal rooms have the same drawing (T-07).
- All ground is laid stone, so all walls are straight and built. The 8 doors in the brief are open, 12 px wide.
- The partitions in eleven rooms, each side as one straight line.
- The hall edge as one full ledge, and the terrace below it with pale lines, as an unseen wall stops people both ways.

## Moved or left out on purpose
- Wall niches, half pillars, corner jogs of about 1.5 yalms and the dead-end doorways: the walls run straight past them.
- The outer walk behind the arcade of the terraces: the data has no floor there.
- The four free pillars with low bases in the rooms at (1052,896) and (1052,1152): small posts. The four great pillars are left to the decorator.
- The heights of the floor colours are left as compose works them out. A lower scale was tried and did not darken the terrace: the difference of 4.5 yalms shows by the ledge and its shadow only.

## Unsure
- Six doorways have a shut door leaf that the list of doors does not name: (1372,896), (1372,1152), (1052,832), (1052,1472), (1308,704) and (1308,1344). They are drawn shut by E-01. Whether they ever open is a question for the editors.
- Whether anything in the game carries people to the terraces. The data has no way.

## Checks
- `svgq.py lint` names 33 loose ends: three in each of the eleven rooms with partitions, where a partition really ends.
- `svgq.py reach` names three islands: the connected area, as the map has no exits, and the two terraces.
