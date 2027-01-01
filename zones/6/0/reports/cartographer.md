# Bearclaw Pinnacle, 6/0, round r0

## This round: ticket-2026-12-31
- F001: the north end of ledge-1 now bends north-west along the step, to an open end at (973, 553). South of y 612 it is unchanged.
- F002: new ledge-2 on the edge of the shelf before wall-3, from (1146, 1396) by (1149, 1410) to (1165, 1427), both ends open.
- Nothing else in the drawing changed. Both lines were checked against the heights, every 4 px, and in the preview.
- svgq.py lint still names the open ends of both ledges; they are open on purpose.

The rest of this report is about the whole drawing, as the last run left it.

There is no game map; shapes come from the texture and height maps and the 3D view.

## Drawn
- One natural tunnel from exit z060 to the cave in the north-west. Traced lines kept their ids, changed from built to natural; the missing edges are drawn by hand.
- The crevasse as a pit.
- A ledge about 2 yalms high on the east side of the cave, and one of 1.2 to 1.5 yalms at the inner side of the bend.
- 64 px of the way past the exit.

## Left out on purpose
- The rest of the tunnel past the exit, with its three traced lines (wall-t36d51, wall-t5081a, wall-tc1563).
- wall-tc6bf8, wall-te8e36 and wall-t351f2: lines inside the crevasse or on its rim, replaced by the pit's outline.
- Shelves nobody gets onto; the wall runs along their foot.
- A line at the unseen wall before the crevasse; the pit's outline closes the way there.
- The passage to 6/105, which lies outside the map.

## Unsure
- Whether the crevasse should be drawn at its full length (380 px), or only the part near the cave.
- Whether people can get past the unseen wall in the game. The data says no; nobody has tried it.
- The rise on the outer side of the bend, at about (1094, 1434), has no line: up to 1.5 yalms over about 12 px, near 45 degrees and with no sharp edge in the heights. It is close to the limit of what people can walk up.
