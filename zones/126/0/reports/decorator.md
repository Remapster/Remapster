# Qufim Island, map 126/0: decorator, round r0

No feedback and no open findings. The work is for the two points of the regeneration ticket.

## Changed
- Sea of Shumeyo stands where `water-names.json` puts it, (1414, 386), in one line instead of three. That is also where the game map prints it. It is clear of the coast and of the grid lines.

## Looked at and left
- The sea was already drawn to the edge of the map on all sides, so `decor.svg` is unchanged. In the preview the name stands on full colour, and the water fades softly beside the land in the north and at the east edge.
- Pit fill (W-12): no case for it among the decorator's shapes. The hole at (1008, 944) is water in the data and on the game map, and keeps its water (F005).
- F002 and F006 are kept: nothing stands between Behemoth's Dominion and its arrow, and the grid line runs between the first two lines of Lower Delkfutt's Tower.

## Unsure
- North of the coast ends at (296, 346) and (586, 304) the water stops beside the land with no shore line. Neither the data nor the game map shows one.
- The game map draws the tower from the side. From above it has its true place and leaves the north-west cave visible, but it looks less like the game map.
- `svgq.py labels` still marks two labels. Lower Delkfutt's Tower: its box touches the tower, the coast and a grid line, but in the preview the letters are clear of them. Port Jeuno lies on the sea.
- The leader of Delkfutt's Tower crosses both sides of the cave corridor.
- The conduits have the thin brown line of decorations, not the landmark outline: at 5 to 10 px wide the thicker line fills them.
