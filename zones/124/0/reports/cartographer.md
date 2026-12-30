# Yhoator Jungle, cartographer, r1 of the regeneration run

## Findings
- **F006** (r1), done: the shafts at the far ends of the two caves are drawn as pits, one outline round each pair, at (1392, 1386) and (1138, 1079). They are 1 to 3 px larger than the shafts, so that the fill shows. The eastern one lies under ground of the clearing that people walk over.

In r0 there were no findings. I worked on the two new remarks and left the rest of the drawing as it was.

## Remarks
- **tunnels-dashed**: done. All 35 tunnels are covered ways now: floor in the paper colour, sides as dashed rm-s-trail, both mouths open. Course and width are the same as before. The clearings and swamps keep their field floor and solid walls, which end at the mouths. The pits are as they were. The ways past the five tunnel exits are dashed too, with paper floor, so that the colour does not change at the exit.
- **temple-broken-stairs**: done. A straight ledge closes the front gap of the eastern temple (x 1229, y 1127 to 1135) and of the southern one (y 1325, x 1030 to 1038). The south-eastern temple stays open.

## The ticket
- The woods of tree-jungle and the exit names with their map numbers are the decorator's. I changed nothing for them.

## Placed on purpose
- Each mouth lies 3 to 8 px inside the point the remark gives, where the way narrows under the bank. I took the places from the texture map and checked only a few in 3D.
- The dashed pieces under the two swamps now start on the line where their tunnels end, a shift of 1 to 3 px.

## Unsure
- The tunnels at (984, 1008) to (1000, 1007) and (950, 1073) to (958, 1071) are so short that each side has only a few dashes.
- Whether people inside the two temples can drop out over the new ledges comes from the data (a drop of 2.1 yalms with no way back at both places) and was not tried in the game. The handoff tells the decorator which way an arrow would point.

## Still open from before
- `svgq finish` lists about 600 drops with no line beside walked floor. Most of what I looked at in the earlier run were bank ends at tunnel mouths and temple edges. I did not go through them again.
- The south-western corridor of the south-eastern temple, ending at (1235, 1509), has no zone line in the data and is drawn closed.
- The pits at the six dead ends and the two cave ends have no floor in the data below. If they lead to another zone, they are holes.
