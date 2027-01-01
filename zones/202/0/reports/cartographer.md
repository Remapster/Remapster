# Cartographer, 202/0 Cloister of Storms, r0

**This round:** one change, the rest is as the last run left it.
- ticket-2026-12-31 and F001: the pointed notch in F-3 is now a shallow round bulge with its tip at 775,400. Wall and floor edge moved alike. The height map agrees with the remark: the rock ends at about y 400 there.

The rest of this report is from the first drawing and still holds.

**Drawn:** one natural floor and one wall line, from the exit to The Boyahda Tree round the arena and back, open only at that exit; a short piece of floor past the exit in `context`.

**How the line was found:** the trace gave only 7 short lines, so I drew the rim by hand along the foot of the rock: where the ground in the height map gets steeper than 45 degrees, checked against the walkable floor. The ids of the traced lines are not kept. Four of them (wall-t0750a, wall-t5b9df, wall-t86067, wall-tef2ae) lie wholly or mostly under the new line.

**On purpose**
- Traced lines not drawn: wall-t2f7e9 (the back of the south shelf), wall-t155c6 and wall-tc1ab5 (beside the way past the exit).
- The south shelf is left out as raised rock. The remaining drop beside walked floor in the check, 978,1544 to 1126,1582, is its back wall.
- The floor runs through the square hole in the data at 1036,1412.
- The floor reaches the rock in the east bay (about 1255 to 1300, 490 to 590) and on the west side of the way, past the walkable data.
- The step in the data's edge at the west of the arena (896 to 936, 1313) is drawn as a slant, as the rock runs there. Small nooks at 822,369 and 1053,535 are smoothed out.
- The tone heights are left as mapgen sets them.

**Unsure**
- At the bulge the walkable data keeps clear of a larger wedge, down to about 778,428. The height map shows a gentle slope there, so it is drawn as floor; it was not tried in the game.
- Where the protocrystal stands. Its marker is on the rock; the square hole at the passage is likelier, but that is a guess.
- Whether something unseen stops people at the straight edge of the data in the east bay (x 1256). `stops.geojson` has no lines at all.
- The south shelf: steepness was measured, not tried in the game.
