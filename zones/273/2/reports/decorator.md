# Decorator, map 273/2 (Woh Gates), r0 of the run of 2026-12-31

- **ticket-2026-12-31**: not done as asked. It wants "Ra'Kaznar Inner Court" beside the teleport at (1022, 1178), by N-02. But the brief marks that spot "people only arrive here", and N-02 also says that places of arrival have no name. The ticket leaves that sentence out. The editors' rule ranks above it, so the spot stays without a name.
- **New label**: "Marjami Ravine", type door, above the north crystal (1087, 798). The brief marks that teleport "people only leave here", to zone 266, so N-02 asks for its name. The ticket did not ask for this one and says nothing else needs to change; to undo it, take `teleport-marjami` out of `labels.json`.
- Crystals and arrows are as they were.

## From the run of 2026-12-27

- **F001**: partly. The three crossings are open edges, not rock, so each has a red one-way arrow now, from north to south. They are in their own size, which is tight in ways 21 px wide.
- **Feedback**: none.
- **Landmarks**: a crystal in each of the two round dead ends, at (1087, 798) and (1022, 1181). The game map does not draw them; the texture and the 3D view show them, and without them the ends look empty.
- **Water, stairs, trees**: none. The slopes have no lines across them in the texture, so they are ramps. The roots on the cave walls stay out (L-09).
- **Labels**: the game map prints no names. The one label is the teleport's, above.

## Unsure of

- Both teleports' directions are marked by hand in the data, and I cannot test them in the game. If people can also leave from the south crystal to Ra'Kaznar Inner Court, its name belongs there. There is no room right beside it: the nearest place the tool finds is about 100 px south, with a leader across the wall.
- The crystal stencil is large for the small round ends: it fits clear of the walls, but fills much of the height.
- The one-way arrows: the head at the east drop (H-9) just touches the wall's line, and the soft borders pale the walls beside all three. At 60 % of the size they would stand clear. That is for the editors to decide.
- That people can drop there comes from the shape of the ground; I cannot test it in the game.
