# Castle Zvahl Baileys, map 161/16, round r1

- F001, fixed: the floor is laid floor and all walls and ledges are built, straight lines. No position changed.
- Corrected in the handoff: the four climbs are stairs, not smooth ramps as round r0 said. The drawing keeps plain floor there, for the decorator's stairs.

As in round r0:

- Drawn by hand from the height map, checked against the game map: one floor, the closed outer wall, the edges of the four quarters, the drop beside each flight of stairs, and the X of ribs in the middle.
- The quarter edges are slightly uneven in the data, about 1 px; they are drawn straight, as on the game map.
- Left out on purpose: the lines of the teleporter pads, the thin columns, the bulges on the outer wall and the level 1 pieces (no bridge).
- `svgq.py finish` names eight open ledge ends (at the stairs) and small drops at the pads. Both are meant.

Unsure:

- The open ledge ends are now cut square in the preview, where the natural lines ran to a point (W-10). compose decides that; nothing in the drawing sets it.
- The pads reach 1.2 yalm at their steepest places, a little over the climb of 1.0, and have no line, as on the game map.
