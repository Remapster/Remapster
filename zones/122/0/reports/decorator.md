# Decorator, Ro'Maeve 122/0, r1

This run is for the regeneration ticket of 2026-12-31. The gate's arch changed in r0 and two red arrows came in r1; all else is as in the run of 2026-12-28.

## Remark and findings

- **F006** (r1): fixed. A small red one-way arrow crosses each new ledge on the inner ring road, `drop-ring-road-west` at 723,1258 and `drop-ring-road-east` at 1325,1258. They are the only two drops in `stops.geojson`.
- The cartographer's other changes of r1 touch nothing of the decor that had to move.
- **F002, and that part of ticket-2026-12-31**: fixed. The sides of `gate-arch` run straight up at x 1012 and 1036 from y 596 to 562. The dashes are half a px wider than the arch line, so `gate-fill` reaches 1.5 px past the middle of each side to cover them.
- **F001 and F003** are the cartographer's. The preview shows both mended: the covered ways end at the halls' mouths, and the south edge at y 1452 is there on both sides.
- **F004** is for compose. In the preview the dark patches on the walks are still there, at (295, 1070) and (148, 1060) and mirrored in the east. Nothing in the decor makes them; it is in the handoff. The reviewer has since seen them in the finished map too.

## What is on the map

- **Water**: every pool with a drawn water edge is filled, in the pond colour, as on the game map.
- **Landmarks**: the gate of the Hall of the Gods with its spire, the fountain on the north plaza, the dais in both round junctions.
- **Stairs**: two flights in each of the four halls, and the tunnels from the halls to the ruins. The slopes at the north gate and from the south plaza to the inner court show no treads in the texture, so they stay plain.
- **Decorations**: the terrace arcs between the rings and the short rock line on each side of the spire, pale, as on the game map.
- **Labels**: the two exits, the only names on the game map besides the title.

## Unsure

- The two arrows follow the slanted way rather than pointing due north, to stay clear of its walls.
- The name Hall of the Gods and its arrow stand above the spire, not across it as on the game map. The arrow therefore starts far from the road's end.
- Two terrace arcs have no step in the height map; they follow the game map.
- The game map's thin lines across the plazas and in the inner court are left out: they would read as drops on floor people walk.
- The pools count as ponds here (greener), not as lake water.
