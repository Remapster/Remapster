# Review r1, map 275/10

F001 is fixed. F002 (low, for compose) is still open. Nothing new.

## What I am unsure of

- **The closed end at door _pmh (J-9/b3).** It is closed because no floor lies behind the door on any map of the zone, the brief lists no exit or passage there, and the game map closes it. If an editor knows that players leave or are moved on through this door, it should be open and fade like the passages.
- **The dark red cross in the east hall** is plain floor on the map, as the data has walkable floor across it. I did not test it in the game.

## Judged and left as they are

- `finish` is not OK on doors and drops. It reports no line at _pmh, though the wall is drawn at y 1173, and _7mw lies in an open passage. The drops are the same as in r0: pillars, door frames, wall slabs, low blocks and the edge of the red cross.
