# Decorator, map 238/1, round r0

No feedback and no open findings.

Drawn: the two ponds and the Blacktea River; the gold buildings (Optistery and Aurastery with their bridges and west stairs, the two Culinarians' Guild shops, Ensasa's Catalyst Shop, tavern and hostelry with their landings, the two Acolyte Hostel buildings); the residential gate's two huts and arch; the stairs of the cartographer's handoff that no gold building covers, and two flights in the residential tunnel; the arrow for the way south. All 13 labels are clear.

Kept from earlier runs:
- F001: the West Sarutabaruta arrow starts north of the road's end and crosses nothing.
- F003: the Odin's Gate road now has a wall on both sides in the floorplan; nothing to add.
- F004: the Ensasa's Catalyst Shop label has no line through it.
- F006: the south road is in the floorplan; the game map's down arrow stands below it.

Unsure of:
- The last 80 px of the Blacktea River follow the game map, not the data.
- The Aurastery's leader crosses the moat's double wall. `leaders` calls that running along it for 19 px; it is two crossings close together.
- The game map's cross lines at bridge ends are left out, as they would read as walls.

## Round r1

- F011: fixed. The circle in Huntsman's Court is drawn, and the name stands west of the pond with a leader. Its centre is measured from the lower arcs only, as the name covers the rest on the game map; it may be off by 2 or 3 px.
- The floorplan changed (natural ground, the causeway of the Aurastery, the parapet of the gate). I looked at all my shapes there; none had to move.
