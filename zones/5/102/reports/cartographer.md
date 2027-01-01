# Uleguerand Range, map 5/102, round r0 of the run for the regeneration ticket

There were no open findings. Three remarks by Bev on the west cave were new; two are done, one only in part. The other four caves are as they were.

## The remarks

- **way-out-in-low-tunnel, in part.** Not done: the way past exit z05a, north of (880, 1098), is still pale, not dark like the low tunnel at (848, 1125). The height map has no height there, and compose seems to take that of the top tunnel beside it, 84 yalms in place of about 9. I tried 14 changes to the drawing. Some made the way slightly darker, none gave the dark tone. One with another colour class came out grey, unlike any floor on the map, so I did not keep it. This needs a height at that place in the height map, or a way to set it in compose.
  Done: the covered lines of the low tunnel are longer at (875, 1106), (853, 1138) and (816, 1168). The wall of the top tunnel had no gap at (880, 1102) in the preview, and I left it.
- **low-west-tunnel-goes-on, done.** The round end at (721, 1108) is gone. Both sides run up to the middle tunnel, and covered lines show the way on wherever the low sides do not lie under a wall above. These are short pieces at the bends and crossings.
- **top-tunnel-over-middle, done.** The sides of the top tunnel run apart at its south end and stop at 1186. The bend of the middle tunnel shows as dashes under it, and its solid walls begin at 1195. The end of the top tunnel is still open.

## Moved or left out on purpose

- The sides of the top tunnel's south end stand about 5 px farther out than in the data, as the remark suggests.
- The low tunnel's own bend at (848, 1168) has no covered line any more: it would cross the dashes of the middle tunnel's bend.
- The covered lines at (848, 1104) and (751, 1105) stay short and faint, as settled in F005.
- Still left out from the last run: the surface ground over the central cave, exit z050 on the surface, and most of the north cave's west arm.

## Unsure

- Whether the short covered lines are enough to follow the low tunnel in F-9 at normal size.
- Whether map 5/0 also draws the junctions at (1424, 816) and (1360, 720), which here come from the 3D view.
- Whether people fall in through the shafts from the surface, and whether these need markers.

## Checks

`svgq finish` ran on the final drawing. Every place `reach` names is one the handoff calls meant. Still named:

- Two loose ends at (734, 1068) and (734, 1076): the west mouth of the top tunnel, open as before.
- Six doors: _051, _052, _054, _056 and _057 have their foot far above the tunnels, and _058 lies on an open way.
- Two drops of 2.2 yalms at (1357, 1294) and (1363, 1170), in the south cave. They are under 2 yalms long and close to the wall, so I drew no line. I did not look at them in the 3D view.

`scratch/r2.py` holds this round's changes.
