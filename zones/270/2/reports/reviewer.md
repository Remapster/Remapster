# Review r0 of map 270/2, Cirdas Caverns

One finding, for the editors (`data`). None for the roles. All 17 cells looked at.

The name that ticket-2026-12-31 asks for is there: "Ra'Kaznar Inner Court" in two lines beside the north chamber, type door, 8 px from the nearest wall and between two grid lines.

## For the editors

Which way do the two teleports work? The brief's table of exits says people only arrive at the north one (989, 764) and only leave by the south one (922, 1210), to Yorcia Weald. The markers in features.geojson seem to say the reverse. Both are set by hand.

- If the markers are right, the map is right as it is.
- If the table is right, N-02 wants no name in the north, and "Yorcia Weald" beside the south one.

## Routes

- North chamber (H-6) to the north hall (H-7), west through G-7 to the north-west hall (F-7), south through F-8 to the south-west hall (F-9, G-9): open all the way.
- North-west hall round both sides of the rock island (G-8), on through H-8 to the south-west hall: open.
- South-west hall through G-9 to the hall in H-9 and the south chamber (G-9, G-10): open. The chamber has no name; see above.
- H-9 north to the junction (H-8, I-8), south to the south-east hall (I-9), east through J-9 and north to the east hall (J-8): open.
- East hall west through I-7 and H-7 back to the north hall: open.

## Cleared up

- The small raised pieces at (990, 869) and (903, 1098) are roots hanging from the ceiling, seen in 3D. Nothing is to be drawn there.
- `svgq.py finish` lists 4 drops with no line. They are at the foot of the cave wall in the two chambers, beside the drawn wall. The closed cave that reach lists is meant: people come and go by teleport only.

## Unsure of

- The direction of the teleports, as above. I read the marker names zone_to and zone_from_2 by their wording; no file here explains them.
- For the hanging rock at (988, 811), (876, 956) and (1163, 1020) I relied on the cartographer's handoff and the last report, and did not look again in 3D.
- The game map draws the cave up to about 12 px farther east and south in places. The drawing follows the data (M-03).
