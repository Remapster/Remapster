# Decorator notes, map 232-1 (Port San d'Oria), round 1

There were no notes or findings this round.

## Done
- Water: the dock basin, which the game map shows as the green "Airship Docks" area. It is traced from water.webp minus the floor, in two pieces (north of v 700 from x 840, the basin south of it from x 940). It stops at the dock wall at x 1258, as the game map does. It uses `rm-f-pond` to match the game map's green wash. Below v 700, west of the pier, the game map shows paper, so no water is drawn there.
- Landmark: the gold-filled block in the dock square (room 364), drawn as `rm-f-building`, as the game map fills it.
- Labels, each where the game map prints it: Air Travel Agency, Airship Docks, Rusty Anchor Pub, Cargo Room A, Cargo Room B, Regine's Magicmart and North Auction House. Both exit labels are moved up so that they sit between grid lines.
- No decorations. The lighthouses out at sea are scenery the game map does not draw, so they are left out.

## Unsure
- Room 364 or 369 as the Air Travel Agency: the label follows the game map, which points at 364.
- Cargo Room A is 367 (east) and B is 368 (west), read from the game map's leaders.
- The cargo room leaders cross two lines each; see the handoff. The Air Travel Agency leader is reported as crossing the gold block, which lies on the room's own outline.
- The pond class for the basin may look heavier than the game map's pale green.
