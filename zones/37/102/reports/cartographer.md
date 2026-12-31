# Report: Temenos, map 37/102, round r0

There were no remarks and no findings. The game has no map of this place, so shapes come from the texture and height maps, the floor data and 3D views.

## Drawn
- The main hall, two wings and two teleporter chambers with their corridors. All of it is built, on laid floor. Both sides are the same drawing, mirrored or moved 320 px.
- Ledges: the four edges of the middle floor (about 1 yalm), the four in the south of the hall, and both sides of the ramp in each wing. They cover all eight unseen walls of `stops.geojson`.
- The outer walls of both chambers, which the traced lines leave out. The shafts are pits; the ways out to the rings and the rings are floor of level 1.

## Moved or left out on purpose
- The arches with closed door leaves and other nooks under 1.5 yalms deep.
- The traced lines across the open doorways, and those deep under the south-west corridor and the rings.
- Pillars, ornaments and their arms.
- The closed door between the wings is a wall line.

## Checks
- `svgq finish`: no drop without a line. It reports four loose ends, where ledges end on a ramp; one island, which is the whole map, as it has no zone exits; and door _111 as narrow, as the opening has the free width between the piers (28 px), not that of the game's box (46 px).

## Unsure
- Whether the door between the wings ever opens.
- Whether people can fall into the shafts and walk on below. Then they are holes, not pits.
