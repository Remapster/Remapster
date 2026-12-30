import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both changes of the feedback are on the map: the south edge of each hall is one ledge without a gap, and a red one-way arrow leads from each down to the sand. The rest reads as before: exits, passage and side ways are open, the names stand clear, and nothing is left to put right."
d['remarks']={"cartographer:hall-south-edges-whole":"followed","decorator:hall-south-drop-arrows":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 208/1 (regeneration ticket)

All 50 cells looked at. No finding, none open. Both changed remarks are followed.

- `hall-south-edges-whole`: `ledge-1` and `ledge-4` run through the points the remark gives and join `ledge-t33952` and `ledge-tdee9b`. The slabs keep their own ledges, and the sand between them is open floor.
- `hall-south-drop-arrows`: one red arrow each at (1206, 877) and (694, 1261), pointing south, K 0.5. The heads lie on open sand, clear of the slabs. The slabs have none.

## Routes

- Eastern Altepa Desert (north-east) to the great hall: L-5, L-3, K-3, J-4, I-5, I-7. Open; the ledge and the red arrow show that it goes on by a drop only.
- Great hall's sand to Eastern Altepa Desert (west): I-7, H-7, G-7, G-6, E-6, D-5. Open; the three rounded side ways are plainly dead ends.
- Great hall's sand to the square hall: J-7, J-8, I-9, H-9, G-9, F-9. Open.
- Square hall to Cloister of Tremors: E-10, D-10, D-9, C-9, C-8. One way, by the drop; ledge and arrow show it.
- Square hall to the passage to 208/2: E-10, F-10, F-11. One way, by the same drop; the passage fades out open.
- Great cave to the south hall, its chambers and the dead end: H-10, H-11, I-11, I-12, I-13, I-14, with J-11, J-12, J-13, H-12, H-13. Open; each chamber is closed at its end.

The game map has no hall, tunnel or name that this map lacks.

## Unsure

- Square hall: `stops.geojson` marks a way back up for some drops along this edge. The remark, from tries in the game, says there is none, and it counts more. I judged by the remark.
- The way past the passage to 208/2 is a guess of the cartographer. I did not compare it with the drawing of map 208/2.
- The floor's tone hardly shows the height, from -9.8 to 20 yalm. That is mapgen's own scale, so it is no finding.

## Flagged by the tools and fine

- reach: exit z5s0 is cut off by the one-way drop, as the remarks say. The eight islands are the slab tops, which people can only drop off.
- drops: six without a line. One is a boulder just under 9 square yalms (916, 1254), one a stone about 1 yalm high (1112, 1232), three are clusters of small pots in the two southern chambers, and one is a boulder that the wall line goes round (1312, 1634). The two with a line just off are at drawn walls or boulders.
- lint, doors, labels, leaders and decor-check: nothing found.
""")
