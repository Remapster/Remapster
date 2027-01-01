# Spire of Holla, 17/101: cartographer, r0

There were no remarks and no findings. The map has no game map, so shapes and positions come from the texture map, the height map and the 3D view.

## Drawn
- One floor: the middle, four platforms and four ragged corners, with a closed rim.
- The platforms' outer sides are built walls. The corners are natural lines, drawn by hand along the visible edge of the floor.
- The bridge in the south, closed at its end, with a ledge on each side where it stands over the south platform.

## Left out or moved on purpose
- The traced square in the middle: only a seam in the floor.
- The traced lines along the foot of the steps: people walk there.
- Notches and jogs of about 1 yalm or less in the platforms' outer sides and in the bridge.
- The lines at the platforms' sides (drop of 0.75 to 1.0 yalm), by W-05.
- The columns and their wings: left to the decorator as landmarks.
- The outer ring of piers and the arc south of it: the shell of the tower, with no floor people reach.

## What the checks still report
`svgq.py finish` is not clean, and I left these as they are:
- lint: the two free ends of the bridge's ledges, beside the steps.
- reach: the arena is an island, as the map has no exit; the handoff says it is meant, so the check passes.
- doors: _0h1, because the sides of the bridge pass through the door's box. The way itself is open.
- drops: 18, at the platforms' sides, the columns, their wings and the web on the north platform.

## Unsure
- Whether the platforms' sides should have a line. Without one, only the decorator's steps and columns show the platforms.
- Whether players ever walk the bridge south of door _0h1.
- Whether the rim in the corners should follow the visible edge, as drawn, or the unseen wall up to about 40 px further in.
