# Decorator report, map 112/0 (Xarcabard), r2

- outpost-name: done. "Outpost", type building, anchor (1023, 1128), on one line to the right at x 1055 to 1174, y 1113 to 1148, with a straight leader of 27 px and a dot. No building drawn. The label and leader checks pass.
- Open findings: none. The three exit labels and decor.svg are unchanged.
- stops.geojson has no drops here, so there are no one-way arrows.
- F005 (kept): the Beaucedine arrow starts at the open end of its road and runs on from it at y 1200.
- Spelling: exits.json and the brief say "Beaucidine Glacier". The game map prints "Beaucedine Glacier", so the label says that.
- Uleguerand Range: name where the game map prints it, arrow pointing north from the open end of the way under the ledge.
- Castle Zvahl Baileys: the game map has no name or arrow here. The name comes from the exit data; the arrow leads on from the bridge.
- decor.svg is empty on purpose: the game map draws no water, trees or buildings, and its ring at (1024, 768) is in the floorplan. No stairs: the climbs are snow slopes.

## Round r1

- The floorplan changed (crevasses as pits, pale far cliffs). None of it touches a label, leader or arrow, so labels.json and decor.svg stay as in r0.
- The far cliffs are pale now, so the handoff entry far-cliffs-pale is gone.

## Round r2

- The floorplan has one new short wall between two crevasses at (662, 882). It touches nothing of mine; labels.json, decor.svg and handoff.json stay as they were.

## Unsure

- The structures with stones on the field, about 15 by 35 px, block the way in the game, but the game map leaves them out. So did I. Plain rocks there would be an option.
- The great tower of the castle is a strong landmark in the game, and the game map does not draw it.
- The Uleguerand arrow points north as on the game map, while the way itself ends eastward.
- The box of "Outpost" ends about 3 px below the y 1145 the remark gives; it keeps 12 px from the wall.
