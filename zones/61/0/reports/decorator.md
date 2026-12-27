# Decorator, map 61/0 (Mount Zhayolm), rounds r0 and r1

## Round r1

- F003, fixed: the lower tunnel to Navukgo Execution Chamber has its own arrow.
- F010, fixed: the seven round stone huts are drawn as plain outlines.
- F001, partly: the area name Halvung moved 21 px west. There is no room within 100 px of its printed place.
- F004, refused: no place on the island clears the N of the dashes without another line touching the coast or a wall.
- The way past z1pe now ends inside the island, so its arrow starts at the new end.

## Drawn

- **Sea:** one shape out to the edge of the map, cut out round all land: Zazalda Island, Vozold Island, both islets and the far coasts. North of the last coast lines the game map draws no shore, so the land's edge there is a guess and has no line.
- **Volcanoes:** both, as on the game map: outline, inner ridges and flat faces, no hatching. The one on Vozold stands over the covered ways, so it has only two faces.
- **Ramparts:** a small circle for the raised block in the middle of each of the four round turrets. The ways up are smooth ramps, so there are no stair lines.
- **Names from the game map:** Sicklemoon Straits, Zazalda Island, Vozold Island, Halvung. All ten exit labels are placed, and their arrows start where the drawn ways end.

## Moved from where the game map prints them

- Zazalda Island and Vozold Island: the game map prints them over the coast line. They now stand on their islands. Vozold Island is wrapped and stands in the west.
- Halvung (the area): about 170 px east, to leave room for Alzadaal Undersea Ruins.
- Sicklemoon Straits: 38 px left of the given position, clear of the south islet.

## Unsure

- **Navukgo Execution Chamber** is tight. The grid line y=1088 runs through its last line, it comes within a few px of the canyon wall, and its N touches the dashed side of a covered way. In the strait it would stand right under a Halvung label and read as one name.
- **Halvung south of the canyons (z1p4)** has a long arrow, about 180 px, across the south canyon. I found no nearer free spot.
- **The second arrows of the two shared names on Vozold (z1pg, z1pi)** are shapes in `decor.svg`, as a label holds one arrow.
- **The covered way at (1488, 658)** fades out like an exit, but the exit list has none there. It has no name.
- **Left out:** the lava tongues on the coast, the dead trees and the round stone discs on the canyon floors. The game map shows none of them.
- `svgq.py labels` still reports the exit labels that stand on water; on this map most exits have no other room.
