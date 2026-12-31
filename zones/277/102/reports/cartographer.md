# Ra'Kaznar Turris, 277/102: cartographer, r0

There were no remarks and no findings. The map has no game map, so shapes come from the texture map, the height map and the 3D view.

## Drawn
- The hall: one floor with one closed line along its rim, a drop on nearly every side. All lines are built. Small jogs of the rim are left out (W-07).
- The east platform: a part nobody reaches, with pale lines (F-03). It ends open at the frame of the grid, as its floor goes on beyond.

## Left out on purpose
- The rims in the middle of the hall and of the north and south diamonds. The pictures show openings and sunken floor there, but the data has level floor over them. `svgq.py finish` therefore still lists 17 drops beside walked floor.
- The west platform: the data has no walkable floor on it (F-04).
- The raised bridge in the east, and the walls of the chamber far below.

## Unsure
- Whether the west platform should show all the same, to match the east one.
- Whether the raised bridge comes down in the game, and people cross it. The hall's edge would then need an opening in the east.
- What people see in the middle of the hall during play: the data has floor there, the pictures an opening.
