# Report, map 194/4, r0 (regeneration ticket)

- **Remark barred-gates**: done. The bars at H-8 (992, 1024) and I-9 (1120, 1088) are each one wall line straight across the corridor, from side wall to side wall: `wall-911` and `wall-912` (E-01). The floor is unchanged and runs up to the line from both sides.
- **Finding F001**: refused. It wanted short wall ends with an opening between them; the remark replaces that, as the bars never open.
- **Handoff**: the entry `gates` said both ways are open. It now says they are closed, and why the floor goes on.
- Nothing else in the drawing was changed.

Still true from the run before:

- The east part (large hall, chamber, round chamber) is drawn, though the game map lacks it.
- The six platforms have a ledge on three sides and are open where the steps go up. `svgq.py lint` calls these ends loose; that is meant.
- The machine has no outline; the decorator adds the landmark.

## Unsure

- That the bars never open rests on the test in the game that the remark names. The 3D view shows bars across the whole arch at both places, but cannot show whether they move.
- The frames of doors _5e6 and _5e7 are wall ends 2 px long; they hardly show at this scale, and lint calls them stubs.
