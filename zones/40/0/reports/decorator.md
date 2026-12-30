# Decorator, map 40/0, round r0

No feedback and no findings for the decorator. New in the floorplan since my last report: the way at I-9 is closed at the fence (F003). I composed the map, looked at the whole of it beside the game map, and cropped all nine listed places with the texture map and the walkable floor.

`decor.svg` and `labels.json` are the original's as it is now, unchanged.

| place | result |
|---|---|
| 1, 7 (F-10) | The cave is gone. No decor stood there; the sea ends under the shore line. |
| 2, 9 (K-6) | No decor or label. How far people get into the cave is unsure, see below. |
| 3, 6 (F-6) | No decor on the new rocks; `rock.15` is the original's. No decor or label in the tunnel. |
| 4, 5 (D-7) | Closed at the rocks. Nothing of mine behind them. |
| 8 (I-9) | Closed at the plank fence, y 1104. In 3D it stands across the whole way. The road ends north of it, as in the texture. Nothing to take out. My last report called this way walkable to its end; that was wrong. |

`svgq.py labels` finds all five labels clear. `decor-check` and `leaders` report only what the approved original has too, so I left it.

## Unsure

- F-6 and K-6: the walkable floor stops at the mouths of the tunnel and the cave, and `stops.geojson` has a short unseen wall at each. At F-6 the mouth looks open in 3D. Nothing of mine depends on it.
- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
