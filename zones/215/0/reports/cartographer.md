# Report, 215/0, run of 2026-12-31, round r0

## This round

- **F004** and **ticket-2026-12-31**: both spots in the west plain are put right, in six shapes.
  - E-8 (638,1025): wall-682 is a small closed rock of its own. The plain's edge runs past it in one line, and the gap between them is floor.
  - F-8 (765,971): the two stubs are gone. The hill wall-627 meets the plain's edge in one point on each side, (767,969) and (757,973).
- floor-100 follows the new lines at both spots. The Tor and the rest of the drawing did not change, and the changes that came from master stay.
- The dark ground ways-west is the decorator's (F005). The handoff says where it has to reach.

## Unsure

- The drawing of 7/0 was not in the sandbox. The shapes come from the points in F004, so they were not compared with 7/0. One point, (758,970) on wall-627, is kept from the old line, as F004 does not name it.
- The foot of the rock wall-682 is about 1 px wider in the texture than the outline from F004. The outline was kept.
- `svgq finish` ends "NOT OK" on two checks, as in the last run. reach names the narrow way near (1360,1202), and drops lists drops with no line. No line in this round touches the narrow way; the list of drops was not gone through again.

What follows is the report of the run of 2026-12-29, as it was.

# Run of 2026-12-29, round r1

## This round

- **F003**: fixed. The west part that floor-457 gained in r0 lay on a row of bones on the cliff, about 2 to 3 yalm under the ledge. The floor now ends at the edge of the ledge, at (1266.5,1169.5).
- The other floors made longer in r0 were looked at again, in the heights and in 3D. They are ledges, not bones. Narrow cracks cut into three of them, floor-407, floor-456 and floor-314; the floor runs on over the cracks. Whether people can step over them was not tested in the game.

Nothing else in the drawing changed. What follows is the report of r0, brought up to date.

# Round r0

There were no findings. The new remark was **tor-fine-lines**. The drawing came with the new floor of Parradamo Tor from 7/0. I compared it with the heights of this zone and changed it where they differ.

## Changed

All of it is on the Tor, on quarter px. The eight floors, with places in px:

- floor-405: the lowest ledge in the north-west goes on west to (1269,1028).
- floor-407: only a sliver was drawn. It is now one ledge from (1294,1033) to (1318,1037).
- floor-402: a little longer in the east, to 1314.
- floor-456: goes on south to (1262,1095).
- floor-401: a little longer in the south, to 1090.
- floor-314: its upper strip goes on west to (1341,1036).
- floor-410: goes on north to (1361,1113).
- floor-460, new: the flat bottom of the shaft in the middle of the top.

The parts at floor-405 and floor-407 are not in the remark's list, or only in part. The heights show them clearly.

## The remarks

- **tor-fine-lines**: done as above. The rest of the floor from 7/0 fits this zone's heights and was kept. Three of the listed places were left out, because rocks with sheer sides stand there: (1370,1050)-(1382,1059), (1369,1159)-(1377,1170) and (1277,1177)-(1286,1182). A fourth, (1264,1028)-(1268,1033), is a rock and a patch of ground shut in behind it.
- **tor-ledges, tor-small-steps, tor-lowest-ledge**: the tested places of the lowest ledge are as on 7/0. Both ways up rise with no step over 1 yalm here.
- **tor-cliff-lines, tor-no-route**: no cliff lines and no route in this drawing.
- **whole-zone**: outside the Tor nothing changed in this run. The changes of the last run in the east maze are still there.
- **hill-maze, boulders, gas-blocked, miasmas, ways-darker**: as before. All 16 gaps have floor through them, and both chains of boulders are closed.
- **pages-not-to-open**: none of them was opened.

## Unsure

- Nothing on the Tor was walked in 215/0. The height map has steps of 0.43 yalm, so an edge can be off by about a quarter px.
- Whether people can step from the lowest ledge near (1371,1054) onto the rock beside it is not known.
- Whether people get out of the shaft at floor-460 is not known.
- Parts of some ledges are under 1 px wide. They are so in the data and were not widened.
- Where a higher ledge hides a lower one, the lower one was kept from 7/0.
- Two small faults in the ground at the foot of the Tor were left and are named in the handoff.
- `svgq finish` ends "NOT OK" on two checks. reach names a narrow way, 5 px wide, near (1419,1193), as in the last run; those lines did not change. drops lists 659 drops beside walked floor with no line. I read only the tallest: they are cliffs of the Tor, which have no line here on purpose, and spots in the chasm and the tunnels, where nothing changed.
- The older open question stays: that people reach the H-7 tunnel by warp is inferred from the marker of Veridical Conflux 8.
