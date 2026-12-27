# Decorator, map 61/0 (Mount Zhayolm), round r0

No remarks and no findings were open.

## Drawn

- **Sea:** one shape out to the edge of the map, cut out round all land: Zazalda Island, Vozold Island, both islets and the far coasts. North of the last coast lines the game map draws no shore, so the land's edge there is a guess and has no line.
- **Volcanoes:** both, as on the game map: outline, inner ridges and flat faces, no hatching. The one on Vozold stands over the covered ways, so it has only two faces.
- **Ramparts:** a small circle for the raised block in the middle of each of the four round turrets. The ways up are smooth ramps, so there are no stair lines.
- **Names from the game map:** Sicklemoon Straits, Zazalda Island, Vozold Island, Halvung. All ten exit labels are placed, and their arrows start where the drawn ways end.

## Moved from where the game map prints them

- Zazalda Island and Vozold Island: the game map prints them over the coast line. They now stand on their islands. Vozold Island is wrapped and stands in the west.
- Halvung (the area): about 190 px east, to leave room for Alzadaal Undersea Ruins.
- Sicklemoon Straits: 38 px left of the given position, clear of the south islet.

## Unsure

- **Navukgo Execution Chamber** is tight. The grid line y=1088 runs through its last line, it comes within a few px of the canyon wall, and its N touches the dashed side of a covered way. In the strait it would stand right under a Halvung label and read as one name.
- **Halvung south of the canyons (z1p4)** has a long arrow, about 185 px, across the south canyon. I found no nearer free spot.
- **The second arrow to Halvung on Vozold (z1pg)** is a shape in `decor.svg`, as a label holds one arrow.
- **The covered way at (1488, 658)** fades out like an exit, but the exit list has none there. It has no name.
- **Left out:** the lava tongues on the coast, the dead trees and the round stone discs on the canyon floors. The game map shows none of them.
- `svgq.py labels` still reports the exit labels that stand on water; on this map most exits have no other room.
