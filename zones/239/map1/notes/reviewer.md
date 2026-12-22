# Review 2, map 239 (Windurst Walls)

F001 to F004, F006 and F008 to F012 are fixed. F005 and F007 stay open, both low and for compose, so for the owner.

Unsure of:

- **North-east islets** (I-2 to K-4): the game's map draws them, the data shows open water. Left as drawn, with their thin outline.
- **South islets** (H-12, H-13): real ground in the data, not on the game's map. They now have the thin shore line.
- **Forest round the lakes**: the data counts it as reached floor; the map leaves it blank, as the game's map does.
- **Way south of the mound** (J-8): open now, about 2 yalms wide in the height map and on the game's map; not walked.

What the checks list and why it is fine:

- `reach`: every exit is reachable. The islands are grass banks between two lines, the mound at J-8 (closed on purpose), towers, islets, or ground cut only by the outline of the passage under the hill.
- `lint`: the free ends are banks that run out, stair sides, or terrace lines that end on a room's outline.
- `doors`: _6n5 has no line; it is Shantotto's back door, inside the house's fill.
- `drops`: the count went from 903 to 897. The list was not gone through one by one.
- `labels`: the grid line through Windurst Waters passes between its rows.
- `leaders`: they cross shore and isle edge, as on the game's map.
