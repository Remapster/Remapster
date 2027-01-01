import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The change of the ticket is in the map: the two west hollows are ponds in the pond colour right up to their lines, with no pit fill and no arrow. The two free-standing rocks in the hall now have closed outlines. All ways are open, and no new fault was found."
d["remarks"]={"cartographer:hollows-with-water":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F010","status":"fixed","why":"wall-12 and wall-13 are closed outlines that follow the foot of both rocks in the height map, with bare paper inside. The stencils outcrop-1 and outcrop-2 are gone, and the way between wall-13 and the hall wall is open."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of the run for ticket #1398, map 173/1

The map has what the ticket asks for: the two west hollows (A-9, B-10) are ponds in the pond colour, right up to their lines, with no pit fill and no arrow (W-12, S-03). F010 is fixed: both free-standing rocks in the hall have a closed outline with bare paper inside. There is no new finding.

## Routes

All were walked again on the finished map.

- Zeruhn Mines to the main hall: O-7, N-6, M-6, L-7, K-8, J-8. Open all the way; the steps in J-8 read as steps, not as a wall.
- Main hall to map 2: I-8, G-9, E-9, D-9, C-9, B-9, A-9. The hall runs on under both bridges, one can pass on both sides of the two rocks in D-9, and the floor between the two ponds is open.
- Zeruhn Mines to the south ledge and the spring cave: K-8, K-9, J-9, I-10, H-9, G-9, F-9, E-9, F-10. Open; the cave is a dead end with pools and the clam.
- South ledge to map 3: F-9, over the bridge at F-8/G-8, E-8, D-8, C-8. Open; the bridge reads as a bridge.
- North ledge to map 4: D-8, D-9, C-9, over the bridge at B-9/C-9, B-10, C-11. Open.
- Ledges down to the hall: no red arrow, as the steps in J-8 lead back up from the same hall (E-09); every drop in `stops.geojson` has a way back.

## Unsure of

- **The water in the west ponds**: this map's own data stops at x 256, so I could not check it here. I went by the remark hollows-with-water, which says it was seen in the game.
- **Two small stones**, at (525, 1248) and (1165, 1120): about 10 px from tip to tip, at the lower limit of W-08. The cartographer left them out on purpose (handoff left-out-rocks), and I did not raise them.

Reports: lint, reach, labels, leaders and decor-check are clean. The doors report's `_4t0` is the giant clam and needs no opening. The drops report lists 46 spots without a line, 4 of them with a line just off; the other 42 are 2 yalms or less. I saw only the tallest 16 of that list and did not go to each spot.
""")
