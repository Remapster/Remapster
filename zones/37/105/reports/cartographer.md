# Temenos, map 37/105: cartographer, round r0

Run for the regeneration ticket of 2026-12-31. The drawing is the last run's, with one change.

## Changed in this run
- ticket-2026-12-31 and F002, done: the floor pieces south of the square pillars are a part nobody reaches (F-03). The wall round each is a piece of its own at half strength, wall-105 in the west tower and wall-205 in the east. The rest of the outer walls, the rims of the shafts and all floors are as they were.
- The handoffs south-panels-west and south-panels-east say so now.

## Sources
There is no game map, so shapes and places come from the texture map, the height map, the floor data and the 3D view.

## Drawn
- Two halls with four side rooms, the raised way between the halls, the two corridors south and the two towers. The map is even from left to right, so the east half is the mirror of the west half.
- All ground is laid stone: built walls and built floor.
- The side rooms are floor with walls (R-02): they have no door in the data.
- Open gates are 24 px wide, the true width of the doorways.
- Each tower: outer wall, open shaft as a pit, the ramp with its two rails, and the round platform on level 1.

## Left out or moved on purpose
- The traced boxes across the side gates and the middle gate: dark panels over the frames, no walls.
- The gate frames, which stand out about 1.5 yalm, and the small steps in the side rooms' walls (W-07).
- The three narrow gaps in each tower's outer wall (NW, NE, S), under 2 yalm wide. The square pillars SW and SE are as narrow, but they block the way round, so they are drawn.
- The traced line across the ramp, the feet of the pylons, the pylons and their beams.
- The traced lines of the east corridor lie at -88, under the floor. The walls stand where the floor ends (x 1147 and 1221), as in the west.

## Unsure
- Whether people can fall into the shafts. The data has a plane there (-84 west, -100 east) that no picture shows. Drawn as a pit.
- Whether anybody gets onto the sloping panels round the shafts. North of the pillars they join the corridor; south of them they are cut off and have pale lines. All are drawn as floor.
- Door _114: its box is 46 px wide, the doorway 24 px. `svgq doors` calls it narrow for that reason.
- The two markers set by hand stand on the cut-off floor, not on the platforms.

## Checks
- `svgq finish`: no loose ends, no drop without a line. `doors` names _114 (narrow) and _11u (no line); both are explained in the handoff.
