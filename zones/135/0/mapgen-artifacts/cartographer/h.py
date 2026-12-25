import json
B=["decorator","reviewer"]
h=[
{"id":"castle-gate","for":B,"text":"Gone exit (table 2). The castle gate is a shut portcullis at x 526, so a built wall stands across it. The bridge behind it is still in the data but nobody reaches it: it stays, marked data-unreached. It is no exit and needs no exit label or arrow.","applies_to":{"box":[466,936,534,953]},"meant":True},
{"id":"tunnel-dead-end","for":B,"text":"Gone exit (table 3). The former way to Uleguerand can still be walked to about x 788 and ends there: a covered way with its own dashed line across the end. The way in runs under the upper ledge (wall-19, wall-20), as in the original, so it reads as an island to svgq reach. No exit label.","applies_to":{"box":[748,843,789,855]},"meant":True},
{"id":"road-blocked","for":B,"text":"Gone exit and gone ground (table 1 and 4). New rocks fill the road between x 1325 and 1338, so the map's floor ends at a wall there, and the gap is the rocks, left as bare paper on purpose. The road behind is still in the data and on the game map, but nobody reaches it: paler lines, open at its east end where the data ends. No exit label.","applies_to":{"box":[1324,1160,1441,1208]},"meant":True},
{"id":"threshold-marker","for":B,"text":"The marker dynamis_threshold at 1322,1178 lies at the very edge of the walkable floor, beside the new rocks. Its position is the data's; an icon there overlaps the wall line.","applies_to":{"box":[1314,1170,1330,1186]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 135/0, round r0

The drawing is the original's (112/0). Only the four places in the brief's table changed. There were no remarks and no findings.

- **Castle, D-7:** the gate is shut in this zone. A wall stands across it at x 526. The bridge behind it stays, marked as unreached.
- **Uleguerand tunnel, F-7:** it can still be walked, but leads nowhere. It is now a covered way of this map, closed at its end near x 788.
- **Beaucedine road, J-9 and K-9:** new rocks fill the road from x 1325 to 1338. The floor ends at a wall in front of them. The road behind stays with paler lines, because the data and the game map still have it.

## Unsure

- The gap of about 13 px at the rocks is bare paper. A rock landmark there may make it clearer.
- The marker `dynamis_threshold` (1322, 1178) lies on the edge of the walkable floor, so its icon will touch the wall.
- `svgq reach` counts islands because this map has no exits. Those outside the three places were in the original, and so were all loose ends but the two at the open end of the blocked road.
""")
