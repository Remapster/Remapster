import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The change this run was made for is there: the gate over the road east is closed to people from the west, its towers and the road behind it are kept, and no arrow is drawn. The rest of the map is as whole as before, and every other way is open. Two low points are left: the closing line stands 1 px beside the gate's two walls, and the name Blacktea River is far from the river, which is for the editors."
d["remarks"]={"cartographer:east-gate-closed-from-west":"followed: wall-107 at x 1408 fills the opening from y 1117 to 1127 and meets both gate walls; towers and road east are as they were",
"cartographer:east-gate-from-east-open-question":"followed: no one-way arrow is drawn and nothing else was changed for it"}
d["new"]=[{"role":"decorator","cell":"K-9/c2","box":[1404,1114,1413,1130],"ids":["east-gate-posts"],"severity":"low","category":"design",
"title":"The closed gate has a jog of 1 px in its line",
"text":"wall-107 closes the gate at x 1408, as the remark east-gate-closed-from-west asks, but the two walls it joins, east-gate-posts, stand at x 1409. The middle piece therefore sticks out to the west by 1 px, with a small round step at y 1117 and at y 1127, and the gate reads as three pieces and not as one wall. Lines that meet share an end point (M-02). wall-107 has its place from the editors, so move the two posts to x 1408: from (1408, 1102) to (1408, 1117) and from (1408, 1127) to (1408, 1141). The towers east-gate-north and east-gate-south stay where they are."}]
d["changes"]=[{"id":"F008","status":"open","why":"unchanged: the name still stands about 150 px south of the river's end, on bare paper; only the editors can change its given position"},
{"id":"F009","status":"fixed","why":"at zoom 16 the paper fill meets the inner edge of the bank line all the way down, no ground shows between them, and the bank line keeps its width; stopping at the edge and not at the middle of the line is a good reason"}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review r0 for regeneration ticket #3, 94/1, Windurst Waters [S]

All 78 cells looked at. The gate over the road east is closed as the editors asked. F009 is fixed. F008 stays open, for the editors. One new finding, low, for the decorator: the closing line stands 1 px beside the gate's two walls.

## Unsure

- **The gate's jog.** The remark gives x 1408 for the closing line, and the gate's walls stand at x 1409, where the data has the gate. I asked for the walls to move by 1 px, as the remark protects only the towers and the road. The editors may prefer to leave it.
- **The gate from the east.** Nobody knows yet whether people can come out to the west (east-gate-from-east-open-question). The map shows it closed from both sides.
- **The name Blacktea River** keeps its given position, about 150 px from the river's end (F008).
- **The road to map 94/2.** The game map has an arrow at its south end. Ours has none, as the style guide asks for none at a passage.
- **The road east** ends at the edge of the data with no name; I do not know where it leads.

## Looked at and fine

- Huntsman's Court: the game map has two pieces of water and narrow ways inside the court. The data has one paved floor there, so ours is right (M-03).
- reach: the passages at (713, 1567), (965, 1567) and (1357, 1567) are grassland, river bed and hill, no ways. The closed way at the east gate is meant.
- doors: _2m5, _2m6 and _2m7 lie inside a gold house (R-06); _2m1 is the closed gate.
- labels: Huntsman's Court is flagged by its box only; the letters keep clear of both walls.
- leaders: the four that end on no floor end on gold houses in the water.
- drops: I looked closer at three places, the railing at y 672, the benches at y 882 and the fence at (1488, 1234): clutter or land behind the road. The tallest on the list lie at the gold houses. I did not follow up every line.
""")
