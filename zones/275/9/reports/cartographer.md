# Outer Ra'Kaznar [U1], 275/9: cartographer, r1

## Finding
- F003, fixed: all corridors are 18 px wide, on the edge of the walkable floor, and 12 px at each doorway. The halls changed only at their doorways; the chambers keep their shape.

## On purpose
- Chamber mouths without a door are drawn as doorways too: they have the same stone frame as those with one.
- The passages to map 0 at (832, 875) and (907, 800) have no door in the data and stay 18 px wide.
- Square hall: a pointed pedestal in the middle of each wall. The tracer missed these.
- Long hall: slanting walls at the low end, cut corners at the high end, and the drops on both sides of the ramp. The game map has a plain rectangle.
- Left out: the plinth arms behind the walls, the level 1 pieces, the wall brackets, and the sealed corners behind the slanting walls.

## Left in the checks
- lint: two loose ends at (905, 1126) and (951, 1126), where the drops beside the ramp run out. Their square ends are F002, for compose.
- drops: the steep faces at the north end of the side strips, and two pedestals too small for a line.

## Unsure
- The walls people see stand about 2 px inside the floor's edge, so the corridors are drawn a little wider than they look in the game. The zone's other maps do the same, by F003.
- Whether the other maps also narrow the chamber mouths that have no door. Those maps are not in this folder.
- Past the six doors the way is drawn 12 px wide, as the doorway is.
