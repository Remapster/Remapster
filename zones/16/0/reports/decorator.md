# Decorator, map 16/0, r0

## This run, round r0

One new remark, no findings for the decorator.

- ticket-2026-12-31: it holds, and is done. The round device in J-7 now has the name Hall of Transference, small and pale (type door), on two lines south of the island, with a thin line to a dot on the device.
- Why it counts as a way out and not only a place of arrival: the brief's table of exits says it leads to zone 14, its marker carries that zone, and the data has an event box on the device (e0g0), as wide as those of the memory streams (3.5 yalms). A plain arrival in this data, z0g1, is a zone line marked as arrival.
- The other four devices (886,863; 949,1059; 1342,1567; 1410,674) have smaller event boxes (2.8 yalms) and no zone. They get no name.
- Why it has a line: on the floor beside the device the name crosses the island's west wall, and looks like the name of the whole island.
- This answers F004 with a name. The handoff tells the reviewer.
- Unchanged: decor.svg, and the name Spire of Holla. The remarks spire-tower-from-front, spire-no-exit-arrow and grid-signs-at-edges stay as done in the last run.
- Looked at: the whole preview, J-7 close up beside the texture map, and the device in 3D. The label, leader and decor checks are clean, but for the note that Spire of Holla is 177 px from its exit, which is meant.

## Earlier run, round r0 (ticket of the three Spire and grid remarks)

Three remarks, no findings. All three are done.

- spire-tower-from-front: the drawing from above (spire-platform, spire-outer, spire-tower, spire-core) is gone. The stencil spire stands in its place in its own size, 71 by 85 px, its middle at 1440,925 and its foot at y 966, with no paper colour under it.
- spire-no-exit-arrow: the arrow is gone; the entry of the exit, its anchor and its link stay. The name stands right of the tower on one line, its left end near x 1534, its middle at y 912 to 915, with no leader. It is 14 px clear of the ground of the Spire.
- grid-signs-at-edges: all 36 pieces are drawn (grid-01 to grid-36, in the order of the remark), with the number, width, turn and mirroring it gives. 35 stand at its px. The one in L-5 is moved 4 px west, from 1543,699 to 1539,699, as its bars lay on the floor of the narrow neck. No piece touches a gate, the name or another piece.
- Unchanged: the three gate end signs. No water, no stairs.
- Looked at: the whole preview and every island close up, and the game map beside it. The label, leader and decor checks are clean, but for the note that the name is 177 px from the exit, which is meant.

The scripts are scratch/r0_decor.py (draws the pieces from the text of the remark) and scratch/r0_check.py (measures them against floor and walls).

## Earlier run, round r0 (yard-fences-missing)

There were no remarks and no findings for the decorator. The run is for the remark yard-fences-missing, which is the cartographer's: the missing pieces of fence on the South-West Island are now drawn (wall-91 to wall-106).

- Unchanged: decor.svg and labels.json. The new fences touch no decor and no label. The label, leader and decor checks are clean.
- Looked at: the whole preview, the South-West Island beside the texture map, the Spire and its exit beside the game map and the texture map, and all islands on the game map.
- The exit to Hall of Transferrence (F004) still has no name. That question is with the editors.

## Earlier run, round r2

The cartographer shortened two fences on the South-West Island (wall-34 and wall-65), so that the way near 834,1077 is open. They touch no decor and no label: decor.svg and labels.json are as after r0. The way was looked at in the preview.

## Earlier run, round r1

The cartographer added the iron fences on the South-West Island (wall-34 to wall-84). They touch no decor and no label, so decor.svg and labels.json are as after r0. The preview of the yard was looked at beside the texture map.

## Earlier run, round r0

There were no remarks and no findings for the decorator. The run is for the remark openings-are-pits, which is the cartographer's: the seven openings are now brown pits. None of the decor lies on them, and the sign in the large one stands on its light platform.

- Changed: the exit label, Spire of Holla. It stood right of the Spire, 151 px from its arrow and without a leader. It now stands left of the arrow, close enough to need none (N-10).
- Unchanged: decor.svg. The Spire of Holla on its platform is the only landmark on the game map. The small structure in each of the three gate ends is a decoration.
- Water: none. The game map and the data show none.
- Labels: only the exit. The game map prints no name on the islands.
- Stairs: none on the walkable floor. The low step at the foot of the Spire is left out.

## Unsure

- The three gate end signs can go if the map should show only what the game map shows.
- The spots of dead plants on the islands are left out, as the game map does not show them.
- Two things by the fences are left out, as the game map shows neither: the hanging growth over a round dark spot inside the yard, near 889,1113, and the four brick pillars round a low platform near 960,1056, beside a promyvion_exit marker. If the pillars are wanted, the other promyvion_exit places should be looked at too, so that all are treated alike.
- The piece in K-7 (1393,866) stands on a slope: its left leg ends a few px above the edge line. The px of the remark are kept.
- Four large pieces (K-9, E-5, D-7, K-5) have a corner of the foot 1.5 to 2.2 px past the middle of a slanted edge line. It hardly shows, so the px of the remark are kept.
- Hall of Transference: the data shows that something happens on the device and where it leads, not the event itself. If a check in the game shows that people only arrive there, the name has to go (N-02).
- 20/0 is not in this folder, so its name was not compared. This one follows N-02. 20/0 may have no line to its device.
- The name is spelled Hall of Transference, as in the brief's table of exits. F004 and older reports write Transferrence.
