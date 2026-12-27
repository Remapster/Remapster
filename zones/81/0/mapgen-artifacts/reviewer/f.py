import json, pathlib
o = pathlib.Path(__file__).resolve().parent.parent / 'out'
p = o / 'review-delta.json'
d = json.loads(p.read_text())
d['summary'] = ("The map is close to done: cliffs, river, bridges, roads, city wall and both exits match the data and the game map, "
                "and every way is open. One rock in the hidden basin is missing. The rest are blemishes: a tree on a road crossing, "
                "a hill symbol against a rock's line, and square wall ends.")
d['new'] = [
 {"role": "cartographer", "cell": "K-8/d2", "box": [1430, 982, 1450, 1034], "ids": ["wall-29"],
  "severity": "medium", "category": "missing", "title": "The basin's southern rock has no line",
  "text": "The basin has two rocks of the same size, with their tops at (1440, 992) and (1440, 1024). Both rise to 70.6 yalms from about 55 at their foot. Only the northern one is drawn, as wall-29, and that sits too far south: it spans y 990 to 1006, while the rock in the texture spans about 984 to 1000. The southern rock is drawn as plain floor, though walkable.geojson has a hole there. Right: a second closed outline round the southern rock, about x 1432 to 1448 and y 1016 to 1032, with its floor taken out, and wall-29 with its hole in the floor moved about 6 px north. The grass between them, near (1440, 1010), stays floor."},
 {"role": "decorator", "cell": "I-9/c3", "box": [1158, 1145, 1198, 1192], "ids": ["tree-32"],
  "severity": "low", "category": "readability", "title": "tree-32 hides the road crossing",
  "text": "tree-32 stands with its left half on the crossing of road-4 and road-6, just east of the footbridge, so it is hard to see that the roads meet. The game map has this tree east of the road, at about (1192, 1168), and the crossing free. wall-18 is in the way there. South of wall-18 there looks to be room between road-6 and the cliff, with the tree's middle at about (1214, 1190). Any spot near there that keeps clear of the road, the wall and the cliff is fine."},
 {"role": "decorator", "cell": "J-6/b4", "box": [1256, 783, 1294, 818], "ids": ["hill-13"],
  "severity": "low", "category": "design", "title": "hill-13's foot runs into the rock's line",
  "text": "The left foot of hill-13 ends on wall-28 at about (1261, 812), so hill and rock read as one shape. The handoff ridge-hills wants the hills behind the rocks, clear of their outlines. Right: hill-13 a few px further east or north, so that its foot ends on open ground."},
 {"role": "compose", "cell": "I-9/d2", "box": [1196, 1110, 1204, 1168],
  "ids": ["wall-13", "wall-14", "wall-17", "wall-18", "wall-19", "wall-20", "wall-22", "wall-57"],
  "severity": "low", "category": "design", "title": "Some free wall ends are cut off square",
  "text": "W-10 has a wall that ends in the open taper to a point. These ruin walls end square in the open: wall-17 at both ends, wall-18 at its north end, wall-19 at both, wall-22 at both, wall-13 and wall-20 at their east ends, wall-14 at its south end, wall-57 at its west end. Others, such as wall-15 and wall-16, taper at every free end. The lines in drawing.svg are plain paths that end in the open, so the cause seems to be in compose. Also in: H-11, I-11, J-11, G-12."},
]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
(o / 'report.md').write_text("""# Review r0 of 81/0, East Ronfaure [S]

All 43 cells were looked at. Four findings: one medium (cartographer: a rock in the hidden basin has no line), three low (two for the decorator, one for compose).

## Unsure

- **The basin's rocks (K-8).** The walkable data lets people onto part of both rocks from the grass between them. I went by the height, about 15 yalms on a steep face, and by the northern rock, which is drawn already.
- **Square wall ends.** I did not find out why compose tapers some free ends and not others. Several of these pieces are shorter than the 28 px of a taper, but not all.
- **Cheval River.** The name stands about 330 px east of the river, far from where the game map prints it. The decorator says its place was given in `water-names.json`. That file is not in this folder, so I took the handoff's word and raised nothing.
- **Closed valley in the west (G-9, F-9).** The data counts the valley behind the palisade as reached, but nobody found a way past. I kept the palisade closed and the lines behind it pale.

## Flagged by the tools, and fine

- `doors`: _290 and _291 stand in ways that are open on the map.
- `reach`: the three islands are the south land, its yard and the west valley, all meant.
- `leaders`: the river's leader ends in the water, and crosses the cliff once and a road band that has no lines.
- `lint`: the loose ends are free-standing ruin walls.
- `drops`: I looked at the tallest ones listed: the fort's tower, the gatehouse and ruin walls. I did not go through all 1861.
""")
print('ok')
