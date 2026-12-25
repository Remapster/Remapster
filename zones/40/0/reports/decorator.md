# Decorator, map 40/0, round r0

No feedback and no findings this round.

`decor.svg` and `labels.json` are the original's, unchanged. I compared the preview with the game map over the whole map, and with the texture map at each place in the table of differences.

| place | result |
|---|---|
| 1, 6 (F-10) | The cave is gone in the drawing. No decor stood there; the sea still ends under the shore line. |
| 2, 8 (K-6) | The cave ends blind, as drawn. Nothing to add. |
| 3 (F-6) | The new rocks are part of the wall line. The small rock beside them (`rock.15`) is still there. |
| 4, 5, 7 (D-7, F-6, I-9) | The exits are gone, and there are no exit labels. The ways fade out without a name. |

The outpost still stands (3D view), and the game map still draws the lighthouse, the roads, the mountains and the islets.

`svgq.py labels` finds all five labels clear. `decor-check` lists rocks, the lighthouse and the road lying on wall lines, and `leaders` says the Outpost leader crosses two lines. All of that is the original's approved work, so I left it.

## Unsure

- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
- F-6: from the south, the new rocks hide the tunnel mouth. I did not confirm that the gap is open.
- I-9: a low fence crosses the whole gate. It is not in the table of differences, so the way stays open.
