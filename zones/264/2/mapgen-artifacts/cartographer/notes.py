import json
pts=[(811,1062),(827,1016),(850,1009),(876,1008),(876,964),(1246,862),(826,1208),(869,1208),(942,1208),(986,1208),(992,1208),(1001,1208),(1003,1060),(1004,1124),(1011,1080),(1061,1080),(1120,1080)]
a=["decorator","reviewer"]
h=[
{"id":"banks","for":a,"text":"Only the paths are floor. The green bank tops, 6 to 10 yalms up, are left as land, though walkable.geojson counts them as floor: the surveyor found no way up to them (bank-tops). No player has tried it.","applies_to":{"box":[744,820,1264,1212]}},
{"id":"game-map","for":a,"text":"The game map shows only a faded wood, no paths. All shapes come from the texture and height maps, so the drawing cannot match its lines.","applies_to":{"box":[744,820,1264,1212]}},
{"id":"tree-north","for":a,"text":"The bump in the wall is the foot of a great tree. Its roots run into the bank to the south-west, 4 to 7 yalms high, so the only way round is north and east of it. It needs a tree as landmark at about 903,993.","applies_to":{"box":[888,980,916,1010]}},
{"id":"tree-west","for":a,"text":"The same: a great tree joined to the bank on its north-west side; people pass east and south of it. It needs a tree as landmark at about 835,1168.","applies_to":{"box":[820,1154,848,1184]}},
{"id":"hollow-tree-room","for":a,"text":"The east end of this clearing is the inside of a huge hollow tree, entered from the west. It needs a landmark to make sense. The floor inside climbs to about 9 yalms at the back.","applies_to":{"box":[945,1155,990,1196]}},
{"id":"boulder-gap","for":a,"text":"The gap between the boulders is about 4 px wide in the data. Both edges are moved back on purpose, to about 8 px, so that the way reads as open.","applies_to":{"box":[1030,1022,1050,1038]}},
{"id":"thickets","for":a,"text":"The four doors are thickets of purple bushes across an open path: _7by at the west passage, _7bj at the south-east one, _pea at 1004,984 and _pe9 at 1132,984 inside the map. The path is drawn open at all four, and svgq.py doors calls the last two 'wall through' only because the banks beside the path touch the door's box. The brief also names a door _7bl at the south passage, 908,1208, which is not in its table of doors.","applies_to":{"box":[870,970,1140,1212]}}]
for n,(x,y) in enumerate(pts,1):
    h.append({"id":f"bank-top-way-{n}","for":["reviewer"],"meant":True,"text":"This way to the next map lies on a bank top, about 8 yalms over the paths. No floor is drawn there; see banks.","applies_to":{"box":[x-4,y-4,x+4,y+4]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Yorcia Weald [U], map 264/2: cartographer, r0

There was no feedback and there were no findings.

## What I drew
- The forest paths and clearings as one floor of natural ground, with natural walls along the foot of the banks. The bank with paths all round it, at H-8/I-8, is a closed outline.
- Three openings to the other maps: west (876, 984), south (908, 1208) and south-east (1100, 1080), each with a short way past it.

## What I moved or left out on purpose
- The game map shows only a faded wood, so the shapes come from the texture and height maps.
- The traced lines often run along the top of the bank. I moved them to its foot, where the brown ground ends, and closed the gaps in the two dens. I opened the V shapes at the south and south-east openings.
- The bank tops have no floor. The brief's passages at 8 to 10 yalms lie up there, and I drew none of them.
- The tiny level 1 piece (12 square yalms, near 992, 1056) lies on the bank side and is left out.
- Boulders that stand against a bank are part of its line. Small roots, logs and plants on the paths are left out.
- The gap between two boulders at (1038, 1031) is drawn wider than it is, about 8 px for 4, so that it reads as open.

## What I am unsure of
- Whether players can get up on the bank tops. The data joins them to the paths; the surveyor found no way up. If there is one, more than half of the floor is missing here.
- The surveyor says people walk round the two great trees. By the heights and the 3D view, their roots join the bank on one side, so I drew them as part of the bank.
""")
