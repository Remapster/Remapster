# Uleguerand Range, map 5/102, round r0

There were no remarks and no findings. The zone has no game map for these caves, so shapes come from the floor data, the pictures and the 3D view.

## What is drawn

- The five caves as natural floor with natural walls, open at the six exits to Bearclaw Pinnacle and at each way to the surface.
- The west cave on three storeys. The upper tunnel covers the lower one. Lower walls are dashed where they cross under it, and left out where both run along the same line.
- Five ledges where a step of about 1.7 yalms crosses a tunnel.
- The heights of the floor colours are set to -15, 45 and 105 yalms, so that the storeys of the west cave differ. The central cave is then all light.

The outlines are new lines made from the floor data, not the traced ones, which have spikes at most bends. So the traced ids are not kept.

## Drawn from the 3D view only

- The junction at (1424, 816), which this map's data lacks.
- The junction at (1360, 720) and the start of its two arms.
- The tunnel ends at (720, 1036), (752, 1135) and (781, 1047).

Their places can be off by a few px.

## Left out on purpose

- Surface ground over the central cave, and exit z050 on the surface.
- The rest of the north cave's west arm, which the cut gives to map 5/0.
- A thin strip of the low tunnel beside the high one at (770, 1048), and three smaller ones.

## Unsure

- Whether map 5/0 draws the two junctions as well.
- Whether people fall in through the shafts from the surface, and whether these need markers.
- Whether the crossings in the west cave are clear enough at normal size.
- The colour of the way past exit z05a: the tunnel is low, but it comes out light.

## A command that wrote outside the sandbox

`mg extract view`, run four times, saved four pictures to the surveyor's folder `survey-in/views/`: `low-tunnels-tex-170-248.5-65.png`, `middle-tunnels-tex-170-248.5-65.png`, `high-tunnels-tex-170-248.5-65.png` and `low-tunnels-tex-318.5-170-60.png`. I did not open them, and left them there. Nothing in the drawing comes from them.

# Round r1

- F003, partly: at the high tunnel's south mouth its sides thin out at 1186, and the middle tunnel runs on under it without a gap. The middle walls right under the high ones have no lines of their own, and the high sides go only 3 px past the mouth, as compose squares off a longer end.
- F004, fixed: the way past the west mouth starts at the bend, at x 746, and fades with its sides.
- F005, fixed: the two dark covered lines are under 13 px and faint.
- F006, fixed: the low floor no longer shows beside the high wall.

Unsure: whether the south mouth is clear enough at normal size without a sign of its own.

These changes were made in the drawing itself, so the ids stay. `scratch/build.py` makes the drawing of r0 and must not be run again; `scratch/r1.py` holds the changes.
