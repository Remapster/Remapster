# Decorator, map 40/0, round r0

No feedback and no findings for the decorator this round.

`decor.svg` and `labels.json` are the original's, unchanged. Since the last run the floorplan has closed the ways at D-7, F-6 and I-9. I composed the map again, compared the whole of it with the game map, and looked at each listed place at zoom 5 beside the game map and the texture map.

| place | result |
|---|---|
| 1, 6 (F-10) | The cave is gone. No decor stood there; the sea ends under the shore line. |
| 2, 8 (K-6) | The cave ends blind, as drawn. Nothing to add. |
| 3 (F-6) | The new rocks are part of the wall line. `rock.15` still stands in front of the mouth. |
| 4, 5, 7 (D-7, F-6, I-9) | The ways are closed at their ends. No decor or label touches them, and there are no exit labels. |

`svgq.py labels` finds all five labels clear. `decor-check` lists rocks, the lighthouse and the road lying on wall lines, and `leaders` says the Outpost leader crosses two lines. All of that is the original's approved work, so I left it.

## Unsure

- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
- I-9: a low fence crosses the way at (1151, 1105). The walkable floor goes through it, so I drew nothing. Whether players are really stopped there cannot be told from the data I have.
