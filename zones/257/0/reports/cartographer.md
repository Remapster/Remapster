# Eastern Adoulin, 257/0, rounds r0 and r1

There was no feedback.

## Round r1
- F010: the castle gate is drawn, a wall across the esplanade at x 1443.
- F011: the forecourt and the castle road, east of the gate, have lines at half opacity.
- Nothing else was changed.

## Drawn
- The bridge, the lower town, the ferry hall, the quay, the ramp, the esplanade and the road to the castle, each as floor with walls. All three exits are open.
- Both aqueducts, the edge of the town and the coast, which the game map draws. Nobody walks there, so their lines are at half opacity (F-03).
- The lines are drawn anew from the walked floor and the pictures, long and straight. Only those that lie on a traced line keep its id.

## Findings of earlier runs, kept
- F003: the castle road is one floor with walls to x 1811 and goes on in `context` to x 1886.
- F004: the aqueducts' outer walls lie on the tower bases' edge, clear of the domes.
- F005: both open ends go on in `context` and fade.
- F006: the street wall at the library is an arc, centre (784,1293), radius 59.
- F008: the mouth of the round bay is open at x 1141, and the ledge starts at y 1049.

## On purpose
- The aqueducts are on `floor-L0`, though they are bridges. With any part of the western one on `floor-L1`, compose lost the tones of the ramp or put patches on the aqueduct. The cost: `svgq reach` reports the ramp and the esplanade as cut off. That is not so. The castle road is cut off, by its gate.
- The ramp's west parapet and the aqueduct's side, 5 px apart, are one line.
- Planters at the street corners are floor. The basins are inside the wall line, as on the game map.
- The houses' ground inside the blocks is left as paper. The brief lists it as floor nobody walks, but the game map shows houses there.
- The two coalition halls are gold on the game map: no outline, their empty groups are removed.
- The tone's main floor is set to 0 and its highest to 41 yalm, so that the climb to the esplanade shows.

## Unsure
- The castle gate: the models show a gateway open between its two posts (about y 1182 to 1203), with no gate leaves. The walked floor stops there all the same, so the wall is drawn without an opening.
- The castle road between its two paved pieces: only one side line shows there.
- The coast north of the ferry hall: the models show no clear shore south of y 478. It follows the edge of the cliff.
- The shadow on the aqueduct beside the ramp (x 1115 to 1141, y 870 to 1030) is on the wrong side. compose draws it.
