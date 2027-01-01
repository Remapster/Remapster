# Decorator report, map 112/0 (Xarcabard), r0

- Regeneration ticket: the two rings, wall-t0286c (F-8) and wall-30 (I-7), are the cartographer's. Both have data-unreached="1" in the floorplan and are pale in the preview. No label, leader or arrow is near them, so nothing of mine moved.
- outpost-name: kept as done in the last run. "Outpost", type building, anchor (1023, 1128), on one line to the right at x 1055 to 1174, y 1113 to 1148, with a straight leader of 27 px and a dot. No building drawn.
- Open findings: none. F005 (kept): the Beaucedine arrow starts at the open end of its road and runs on from it at y 1200.
- Spelling: the exit data now says "Beaucedine Glacier", as the game map does. The handoff entry beaucedine-spelling is gone, and the label's note no longer speaks of the error. The label itself is unchanged.
- decor.svg is unchanged, and empty on purpose: the game map draws no water, trees or buildings, and its ring at (1024, 768) is in the floorplan. No stairs: the climbs are snow slopes.
- stops.geojson has no drops here, so there are no one-way arrows.
- The checks of labels, leaders and decor pass.

## Round r1

- F012: fixed. "Dynamis - Xarcabard", type door, stands north of the Beaucedine road at x 1296 to 1516, y 1130 to 1158, with a short straight leader and no exit arrow. The name comes from the brief's table of exits. The dot is at (1311, 1183), in the middle of the road, about 12 px west of the marker.
- Nothing else changed. The checks of labels and leaders pass.

## Unsure

- The structures with stones on the field, about 15 by 35 px, block the way in the game, but the game map leaves them out. So did I. Plain rocks there would be an option.
- The great tower of the castle is a strong landmark in the game, and the game map does not draw it.
- The Uleguerand arrow points north as on the game map, while the way itself ends eastward.
- The box of "Outpost" ends about 3 px below the y 1145 the remark gives; it keeps 12 px from the wall.
- The place of the Dynamis - Xarcabard entrance is set by hand in the data and not exact, so the dot may be a few px off.
