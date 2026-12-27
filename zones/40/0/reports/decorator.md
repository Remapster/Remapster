# Decorator, map 40/0, round r1

No feedback and no findings for the decorator. The floorplan changed in one place: the way at D-7 now ends at the new rocks (F002). I composed the map again and looked at the whole of it, and at D-7 beside the game map and the walkable floor.

`decor.svg` and `labels.json` are the original's as it is now, unchanged. Nothing of mine stood behind the rocks at D-7, and nothing touches the new wall.

| place | result |
|---|---|
| 1, 7 (F-10) | The cave is gone. No decor stood there; the sea ends under the shore line. |
| 2, 9 (K-6) | No decor or label. How far people get into the cave is unsure, see below. |
| 3, 6 (F-6) | No decor on the new rocks; `rock.15` is the original's. The tunnel stays, as the cartographer explains. |
| 4, 5 (D-7) | Closed at the rocks, where the walkable floor ends. Nothing to take out. |
| 8 (I-9) | The way is walkable to its drawn end. No decor or label. |

`svgq.py labels` finds all five labels clear. `decor-check` and `leaders` report only what the approved original has too, so I left it.

## Unsure

- F-6 and K-6: the walkable data stops at the mouths of the tunnel and the cave, but in 3D both stand open. Nothing of mine depends on it.
- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
- I-9: a low fence crosses the way at (1151, 1105). The walkable floor goes through it, so I drew nothing.
