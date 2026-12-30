# Yorcia Weald (263/0), cartographer, round r0

One remark was new, no findings were open. Everything else in the drawing is as it was.

## Remarks
- **arena-closed**: done. Two natural walls close the way into the arena of Yumcax: wall-52 from (684,1165) to (692,1165) and wall-53 from (673,1175) to (673,1186). Both end on wall-1; the preview shows no gap. The arena, its floor and the piece between the lines are unchanged and at full strength. No arrow, no exit.

## What is drawn
- The whole maze of sunken paths as natural floor, with one wall along the foot of the banks. Banks inside the maze are islands without floor.
- The tunnel in the west as a covered way, and both exit tunnels as covered ways that go on past the zone line.
- The west arena as normal floor, to the bank behind its ring of roots.
- The pond at (882,795): the floor ends at a shore line, the wall runs behind the water.

## How the walls were made
The traced lines are short pieces with many gaps. The walls were therefore drawn by a script (`build.py`, of the run of 2026-12-28) from the edge of the walkable floor up to 3 yalms, simplified and moved 1 px out onto the bank, so that narrow ways stay open. The arena, tunnels, hollow ends, pond and root notches were set by hand. The role guide warns against walling every free floor edge by script. So the outline was looked at over the texture map in every part of the map, and compared with the traced lines: those it does not follow are mostly rocks and stumps on top of the banks. The walls have ids of their own; no traced id was kept.

## Checks
- lint: nothing found. reach: both exits reachable. The arena and the piece of way before it are cut off on purpose (arena-closed); the handoff marks both as meant.
- doors: 13 of 53 still reported. All 53 lie on drawn floor, and reach finds no way cut off. Most of the 13 are boxes that reach into the bank; _7b5 stands free in the east arena, with no wall near it.
- stops.geojson: the longer lines lie along walls already drawn, or round a stump or root at (1016,768) and (1275,964). The unseen walls 0.3 yalm long were not looked at one by one. None got a line.
- drops: 161 short ones have no line, the tallest 3.7 yalms; the list was not gone through again this round. By the last run's check, what is left inside the floor is roots, logs and the four root gates.

## Unsure
- **waypoint_fs** at (1330,977), a marker placed by hand, lies 4 px outside the wall, on the bank. The wall was not moved for it.
- **Banks**: the data counts their grass as reached. It is left out on the surveyor's word, which was not checked in the game.
- **West arena**: people may only walk inside the ring of roots, about 6 to 8 px less on each side.
- **Hollow ends**: whether people can walk up to the back wall of the three hollows.
- **Pond**: its outline is read from the height map, with an accuracy of about 2 px.
