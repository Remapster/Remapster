# Decorator, map 61/0 (Mount Zhayolm)

## This run, round r0 (regeneration ticket)

Remarks:

- covered-way-arrow-c7, done: a red one-way arrow at (437, 911), pointing west, K 0.3. The west slope of the mountain Vozold now ends above the way, at (443, 902).
- covered-way-arrow-j8, done: a red one-way arrow at (1290, 978), turned by 10 degrees, K 0.3.
- lebros-cavern-name, done: "Lebros Cavern", type region, one line, middle at (1488, 592), no arrow and no leader.

The ticket, exits with a map number (all are Halvung):

- z1p8 (west islet): up and right, between two grid lines. Its arrow is short and slanted. It no longer lies on the number of z1pe.
- z1pe and z1pg: 7 px left; the arrow of z1pg is 7 px further left too.
- z1p4: 49 px right, clear of z1p8. Its arrow is unchanged.
- z1p6: 8 px up, off the grid line.
- z1pc: 30 px right and 13 px down, off the grid line. Its arrow is slanted.
- z1pa: up to the land west of the volcano, as the name touched the volcano.
- z1p0 and z1p2 were clear already and stay.

Unsure in this run:

- z1pa stands about 190 px from its exit, with a long arrow. Nearer there is no room for name and number together.
- z1pe, z1p8 and z1p4 stand in a row, with 13 px or a little more between the names.
- E-12 asks for signs where four or more exits lead to one zone. The preview still draws names here, so I placed the names.
- The label z1pe has a field `arrows` with two entries that the preview does not draw. I left it alone.

## This run, round r1

- F013, fixed: the teleport in the small room of K-6 has its name, Aht Urhgan Whitegate, small and pale, on two lines north-west of the room.
- The floorplan did not change, and all else is as in round r0.

# From the earlier run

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
- **Left out:** the lava tongues on the coast, the dead trees and the round stone discs on the canyon floors. The game map shows none of them.
- `svgq.py labels` still reports the exit labels that stand on water; on this map most exits have no other room.
