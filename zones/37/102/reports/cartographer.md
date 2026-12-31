# Report: Temenos, map 37/102, rounds r0 and r1

There were no remarks. The game has no map of this place, so shapes come from the texture and height maps, the floor data and 3D views.

## Drawn
- The main hall, two wings and two teleporter chambers with their corridors. All of it is built, on laid floor. Both sides are the same drawing, mirrored or moved 320 px.
- Ledges: the four edges of the middle floor (about 1 yalm), the four in the south of the hall, and both sides of the ramp in each wing. They cover all eight unseen walls of `stops.geojson`.
- The outer walls of both chambers, which the traced lines leave out. The west shaft is a hole and the east one a pit; the ways out to the rings and the rings are floor of level 1.

## Moved or left out on purpose
- The arches with closed door leaves and other nooks under 1.5 yalms deep.
- The traced lines across the open doorways, and those deep under the south-west corridor and the rings.
- Pillars, ornaments and their arms.
- The closed door between the wings is a wall line.

## Checks
- `svgq finish`: no drop without a line. It reports four loose ends, where ledges end on a ramp; three islands, all meant: the map itself, which has no zone exits, and the strip south of the piers in each chamber; and door _111 as narrow, as the opening has the free width between the piers (28 px), not that of the game's box (46 px).

## Round r1
- F001, fixed: two solid piers in each chamber are drawn. They cut off the strip of floor south of them.
- F002, partly: the west shaft is now a hole, as the chamber of the storey below lies under it. The east shaft stays a pit: only its closed bottom lies below.

## Unsure
- Whether the door between the wings ever opens.
- Whether people who fall into the west shaft walk on in the storey below or are carried away. If carried away, it is a pit too.
- Whether anybody gets to the strips south of the piers. The floor data says so, but the piers look shut. They have full lines for now.
