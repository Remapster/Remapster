# Report of the decorator, 184/15, round r0

No remarks and no findings were open.

- Water: none on this map.
- Landmark: the pale outline of the tower, traced from the game map, at half opacity.
- Stairs: treads at H-6 to G-6, F-7, I-7, I-8, the spiral stairs at H-8, F-9, H-9, J-10, and K-6 to K-7. The height map shows an even climb in each. The 3D views at F-7, I-8, F-9 and K-6 show steps.
- Label: "Basement", where the game map prints it. The game map has no other name but the title, and the brief lists no exits.
- Left out: the paving rings in the round hall at G-9 and in the spiral stairs. The game map does not draw them.

Unsure of:

- Whether "Basement" should be a label, or part of the title.
- Whether the tower outline is too faint or too strong. The data has no shape to check it against.

## Round r1

The cartographer closed the end of the spiral stairs' top turn with a ledge at y 1024 (F001). The treads stop short of it and keep clear, so the decor and the label are unchanged. Only the note on the treads in `handoff.json` now says ledge in place of open edge.

## Round r2

The cartographer drew the whole map anew with built walls (F002). All treads are fitted to the new walls, at the same places; the flight K-6 to K-7 is a little shorter, as the hall now begins higher up. The ends of the tower outline meet the new walls. The label is unchanged. Nothing was open for the decorator.

## Run of 2026-12-28 (regeneration ticket), round r0

The floorplan now ends at the gate _543, as the remarks behind-gate-543-corridor and behind-gate-543-stairs ask. No findings and no feedback were open for the decorator.

- Taken out: the 75 treads behind the gate, at H-6 to G-6 (43), F-7 (10) and I-7 (22). They had no floor under them any more. The lines on stairs at these places in round r0 above no longer hold.
- Unchanged: all other treads, the tower outline and the label "Basement". The outline does not meet the part that was left out.

Unsure of: the same two points as before, whether "Basement" should be a label or part of the title, and how strong the tower outline should be.

## Run of 2026-12-31 (regeneration ticket), round r0

- west-stairs-steps-out: done. Taken out are the 9 treads in the corridor at I-8 and all 38 of the spiral stairs at H-8. All other treads stay. What the rounds above say about steps at these two places no longer holds.
- exit-upper-delkfutts: done. A brown arrow points west along y 1024, from x 1168 to 1116. The name "Upper Delkfutt's Tower" stands left of it in three lines, right edge at x 1102. It has no map number, door symbol or red arrow. The name is centred at y 1016, not about 1008: at 1008 the grid line y 960 ran through "Upper".
- F005: fixed. The tread went out with the rest of the spiral stairs.
- Unchanged: the tower outline and the label "Basement".

Unsure of: whether 8 px lower is fine for the exit name. The label check still reports the grid line, as its text box is taller than the letters. The two older points, on "Basement" and on the strength of the tower outline, are still open.
