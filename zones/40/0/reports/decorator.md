# Decorator, map 40/0, round r0

No feedback and no findings for the decorator this round.

`decor.svg` and `labels.json` are the original's as it is now, unchanged. I composed the map, compared the whole of it with the game map, and looked at the listed places at zoom 5 beside the game map, the texture map and the walkable floor, and at D-7, F-6 and K-6 in 3D.

| place | result |
|---|---|
| 1, 7 (F-10) | The cave is gone. No decor stood there; the sea ends under the shore line. |
| 2, 9 (K-6) | No decor or label. How far people get into the cave is unsure, see below. |
| 3, 6 (F-6) | No decor on the new rocks; `rock.15` is the original's. The tunnel is drawn, but the walkable floor ends at its mouth. |
| 4, 5 (D-7) | No decor or label. **The way is drawn about 110 px past the new rocks, where the walkable floor ends.** |
| 8 (I-9) | The way is walkable to its drawn end. No decor or label. |

`svgq.py labels` finds all five labels clear. `decor-check` and `leaders` report only what the approved original has too, so I left it.

## For the cartographer and the reviewer

- D-7: rocks stand across the way at about x 560. By E-11 the wall belongs there, with nothing drawn behind it.
- F-6: the walkable data stops at the tunnel mouth, about (764, 728). By E-11 the tunnel would go.

Both are in `handoff.json`. The last run's report called these ways closed at their ends and did not mention this. None of my files change if the walls move.

## Unsure

- F-6 and K-6: in 3D both openings stand open, and only the walkable data says that people stop there.
- D-7: the game map still draws the way to about x 460, against the data.
- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
- I-9: a low fence crosses the way at (1151, 1105). The walkable floor goes through it, so I drew nothing.
