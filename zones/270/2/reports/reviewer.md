# Review r0 of map 270/2, Cirdas Caverns

No new findings. All 17 cells looked at. F001 is fixed.

The name at the teleports follows the remark teleport-name, which replaces ticket-2026-12-31:

- H-6: "Ra'Kaznar Inner Court" is gone, as people only arrive there.
- G-9: "Yorcia Weald" stands just below the teleport at (922, 1210), in door type, with no arrow. It is 5 px from the nearest wall and between two grid lines. The words themselves lie in G-10 and H-10.

The regeneration ticket's text still asks for the name in H-6. That is the older wish, so its absence is right.

## Routes

- North chamber (H-6) to the north hall (H-7), west through G-7 to the north-west hall (F-7), south through F-8 to the south-west hall (F-9, G-9): open all the way.
- North-west hall round both sides of the rock island (G-8), on through H-8 to the south-west hall: open.
- South-west hall through G-9 to the hall in H-9 and the south chamber (G-9, G-10): open. The chamber is a dead end, and the name Yorcia Weald says why one goes there.
- H-9 north to the junction (H-8, I-8), south to the south-east hall (I-9), east through J-9 and north to the east hall (J-8): open.
- East hall west through I-7 and H-7 back to the north hall: open.

## Cleared up

- The north chamber is a dead end without a name. That is meant: N-02 gives places of arrival none.
- `svgq.py finish` lists 4 drops with no line. They are at the foot of the cave wall in the two chambers, beside the drawn wall. The closed cave that reach lists is meant (cave-closed): people come and go by teleport only.

## Unsure of

- The markers in features.geojson still seem to say the reverse of the table of exits: zone_to for zone 276 in the north, zone_from_2 for zone 263 outside the cave. The remark settles the map; whether the markers need correcting is for the editors.
- For the rock and roots hanging from the ceiling, such as at (988, 811), (876, 956), (1163, 1020), (990, 869) and (903, 1098), I relied on the handoff ceiling-tips and the last report, and did not look again in 3D.
- The game map draws the cave up to about 12 px farther east and south in places. The drawing follows the data (M-03).
