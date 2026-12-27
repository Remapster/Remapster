import json,pathlib
p=pathlib.Path('out/review-delta.json'); d=json.loads(p.read_text())
d['summary']=("The map is right and easy to read: every way is open, all four exits can be reached, the walls follow the cliff feet and the gorge bottoms, and all landmarks and names of the game map are there. "
 "Only blemishes are left: a rock and a tree that touch the road, and the leader of Crag of Dem, which crosses the wall right at a corner.")
d['new']=[
 {"role":"decorator","cell":"G-5/d4","box":[923,656,951,677],"ids":["rock-7"],"severity":"low","category":"correctness",
  "title":"rock-7 lies over half the road",
  "text":"The upper rock of the pair covers the western half of the road at 942 to 948, 660 to 675, so the road looks blocked. In the data the rock's outline (wall-t9c9c4) ends at x 938, and the texture shows the road clear beside it. Right would be rock-7 about 8 px farther west: it still covers the outline, and the road runs past it. The same, but slighter, in K-7/a3: the right part of the crown of tree-6 touches the road near 1360, 896; about 8 px west and 8 px south it is clear of the road and of the tip of crag-ridge."},
 {"role":"decorator","cell":"K-8/b3","box":[1370,1010,1395,1036],"ids":["landmark.crag-of-dem"],"severity":"low","category":"design",
  "title":"The leader of Crag of Dem crosses the wall at its corner",
  "text":"The level part of the leader, at y 1024, meets wall-te91fe at 1384, 1024, just where the wall bends to the south-west, so the two lines close to a narrow wedge and are hard to tell apart (N-11: a leader keeps clear of lines beside it). At y 1000 the wall runs nearly north to south, and the leader would cross it squarely. Right would be the level part and the name about 24 px higher; the name then still lies between the grid lines at 960 and 1088. That the leader also crosses road-1 is fine: the road has no outline, and the game map does the same."},
]
p.write_text(json.dumps(d,indent=1))
pathlib.Path('out/report.md').write_text("""# Review r0, Konschtat Highlands (108/0)

All 72 cells looked at. The map is sound. Two findings, both low, both for the decorator:

- rock-7 lies over half the road in G-5; tree-6 touches it in K-7.
- The leader of Crag of Dem crosses the wall right at a corner in K-8.

## What I am unsure of

- **The tops of the gorge banks** (south and east gorges). The data counts them as reached floor, and the map leaves them out. I agree with the map: at five places where the walkable floor in the data runs or may run on up the bank, the ground rises about 4 to 11 yalms, most of it within about 3 yalms, against a climb of 1 yalm, and the game map draws the bottom only. I measured five places, not the whole length, and nobody has tried it in the game. If someone can climb up there, floor is missing.
- **The windmills and the crystal ridge** are not on the game map. I left them: they stand in the data and people walk round them. An editor may prefer the emptier plain of the game map.
- **The crystal ridge** is drawn as one closed shape, though people can pass under its raised parts. It is easy to walk round, so I raised nothing.

## The checks

- Reach, lint, doors, labels and decor-check: OK.
- Drops lists 808 places beside walked floor. I looked at the tallest of the list, not at each: they are the gorge banks and the straight ends of the terrain, the windmills, the Crag of Dem and the crystal ridge, none of which needs a ledge.
- Leaders flags Crag of Dem for two lines crossed. One is the road, which has no outline; the other is the wall, in the second finding.
- M-13: the game map has its compass there. Nothing is missing.
""")
