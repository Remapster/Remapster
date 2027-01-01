import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear cave map: every way between the three exits and the caves is open, and the walls and exits agree with the data and the game map. The smaller east pool at J-7 is now a pond with the same fill and edge as the west pool, in the shape the data gives it. Nothing is left to change."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 142/1, Yughott Grotto, regeneration ticket

All 21 cells were looked at. No new finding, and none was open.

- **Remark ticket-2026-12-31, cartographer: followed.** The east pool (J-7, near 1278,912) is cut out of the floor. The hole follows the dark bed in the texture and the edge of the walkable floor.
- **Remark ticket-2026-12-31, decorator: followed.** water.pool-east and its edge have the same classes as the west pool, rm-f-pond and rm-s-water_edge. No strip of paper shows between water and floor.
- **Is it deep enough?** The ticket doubted it, at about 0.3 yalm. The brief lists deep water there, 1.1 to 1.2 yalms under the floor beside it, as at the west pool (1.1).
- The twenty free rocks still have bare paper inside (free-rocks-bare-paper).

## Routes

- Ghelsba Outpost exit to the pool cave, by D-9, D-10, E-10, F-10, F-9: open all the way. The pillar wall-2 in the tunnel can be passed.
- Pool cave to the middle cave, by F-9, G-9: open. The side tunnel at F-9/d3 is a short dead end with a closed end, as in the data.
- Middle cave to the small cave and the great cave, by H-9, H-8, I-8, I-7: open, also the gap at H-8/b4.
- Great cave to the west Fort Ghelsba exit, by I-7, H-8, H-7: open, with its arrow and name.
- Great cave to the north-east cave and the north Fort Ghelsba exit, by J-7, K-7, K-6, L-6, L-5, K-5: open, with its arrow and name. There is floor all round the new pond, so it blocks no way.

## Unsure

- **The line round the two pools.** The how-to of W-12 asks for a closed wall line round a hollow with water; S-04 gives ponds inside the floor a thin edge. Both pools have the thin edge, as the ticket asks for the look of the west pool. An editor may want the wall line; then both need it.
- **The game map shows plain ground at the east pool.** The pond is a known difference from it, by W-12.
- **Map 142/2 may still have its rocks in grey-brown.** This folder has map 1 only, so I could not compare (Z-01).

## What the tools flagged

- reach: twenty islands, all listed as meant: the tops of the rocks inside their ledges.
- lint, doors, drops, labels, leaders and decor-check are clean.
""")
