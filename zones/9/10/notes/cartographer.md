# Map 9/10, round 3

## Notes
- north-rooms-only: still followed. Nothing is drawn past the warps at (992, 928), (1136, 864) and (1136, 928).
- narrow-doorways: done. Walls now stand beside the three doorways, each 10 px wide as measured: x 987 to 997 at y 890, and y 859 to 869 and y 923 to 933 at x 1082. The link between the two rooms has no narrowing in the data and is unchanged.

## Findings
- F001: fixed. The last 27 px of each corridor fade out. The finding suggested about 14 px, but compose fades a piece only when it is longer than the corridor is wide (26 px).

## Left out or moved on purpose
- The half-round pillars and the low floor step in the rooms.
- The door frames are 2 px deep in the data; each is one line, on the room's side.
- The walls are now nine lines, each with its own traced id, because the corridor walls branch off beside the doorways.

## Unsure
- In the south corridor only 11 px stay solid between the doorway and the fade.
