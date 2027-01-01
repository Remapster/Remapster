# Report: 129/8 Ghoyu's Reverie, decorator, r0 of the run of 2026-12-31

No change to `decor.svg` or `labels.json`: both stay empty on purpose. There was no remark and no open finding for me.

## The ticket (F001, F002)

Both are changes to the floorplan, and the cartographer has made them. I looked at them in the preview, over the texture and height maps and in 3D:

- **F001**: the shelf east of the south pit is floor, with a ledge on its chamber side. The pit's rim follows the edge of the shelf.
- **F002**: the hollow has one line along its edge, and the rock stub has none.

Neither needs decor. I put no red arrow there: the data shows no drop, only unseen walls along parts of the edges, and there is no room for one.

## The rest of the map

- **Landmarks and names**: the game map shows none inside the frame.
- **Water**: none.
- **Stairs**: none; the sloping tunnels are ramps.
- **Exits**: none to other zones. The eight passages get no name.

## Unsure

- Whether people can drop onto the shelf or into the hollow, through the gaps between the unseen walls. Only a test in the game can tell.
- The boulder at (1081, 1083) is just large enough for the outline that W-08 now asks for round a free rock. It is in the handoff for the cartographer.
- Two giant shells lie in the big chamber, round (1051, 1146) and (1092, 1138). The game map does not show them, so they are still left out. The stencil `giant-clam` is for Korroloka Tunnel only.

`decor-check` and `labels` report nothing; `reach` lists only the shelf and the hollow, both as meant.
