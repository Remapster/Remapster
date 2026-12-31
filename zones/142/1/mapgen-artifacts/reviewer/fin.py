import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear cave map: every way between the three exits and the caves is open, and the walls and exits agree with the data and the game map. The twenty free rocks now have bare paper inside and keep their outlines, so they no longer read as holes. Nothing is left to change."
d['remarks']={"decorator:free-rocks-bare-paper":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 142/1, Yughott Grotto, regeneration ticket

All 21 cells were looked at. No new finding, and none was open.

- **Remark free-rocks-bare-paper: followed.** rock-1 to rock-19 and rock-long all have the class rm-f-paper, the small ones too. Their ledges are still there. On the map they look like the land outside the caves.
- **floor-8 (H-8/b1):** the changed floor is in the finished map. It carries the exit tunnel on to the north-west, open and fading, along the way the data and the game map show.

## Routes

- Ghelsba Outpost exit to the pool cave, by D-9, D-10, E-10, F-10, F-9: open all the way. People can pass the pillar wall-2 in the tunnel on both sides, as in the data.
- Pool cave to the middle cave, by F-9, G-9: open. The side tunnel at F-9/d3 is a short dead end with a closed end, as in the data.
- Middle cave to the small cave and the great cave, by H-9, H-8, I-8, I-7: open. The gap at H-8/b4 between the first two is a real way.
- Great cave to the west Fort Ghelsba exit, by I-7, H-8, H-7: open, with its arrow and name.
- Great cave to the north-east cave and the north Fort Ghelsba exit, by J-7, K-7, K-6, L-6, L-5, K-5: open, with its arrow and name.

## Unsure

- **The two pools look different.** The west one is a pond, the east one near (1278, 911) plain floor. The data has water in both; the game map shows a darker patch only in the west, and S-01 goes by the game map. An editor may want both alike.
- **Slivers of floor inside the ledges.** Between fill and line a strip of floor of about 1 px shows at zoom 10. It does not show at zoom 2, and F003 was settled with the same strips, so I did not raise it.
- **Map 142/2 may still have its rocks in grey-brown.** This folder has map 1 only, so I could not compare. Z-01 wants both maps alike.

## What the tools flagged

- reach: twenty islands, all listed as meant: the insides of the ledges.
- lint, doors, drops, labels, leaders and decor-check are clean. stops.geojson has no line on this map.
""")
