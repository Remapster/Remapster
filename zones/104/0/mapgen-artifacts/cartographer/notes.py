import json
n=[
("lake-rocks",["decorator","reviewer"],"Three rows of fallen rocks beside Lake Mechieume close the land and are drawn as natural wall lines: north-west, west and north-east of the lake. The walkable data stops at them. The game map draws no line there; stencils of rocks on these lines would explain them.",{"box":[905,600,1150,715]}),
("north-shore",["decorator","reviewer"],"The land north of the lake is drawn as floor because the game map draws it, but no path reaches it. Its north edge at y 546 is closed after the game map; in the data the ground runs on north.",{"box":[916,540,1145,650]}),
("tomb-pocket",["reviewer"],"The valley of the exit to King Ranperre's Tomb (z2w4) is cut off from the rest of the forest by the rock rows, so svgq reach reports it as not reachable. The data has it as a separate piece of floor.",{"box":[770,600,945,715]}),
("water-open",["decorator"],"Lake, islet, river and both arms are cut out of the floor, with their shore lines drawn. The two ponds (Maiden's Spring and the one near 1297,1169) are holes in the floor with no edge: pond and edge are yours. The gaps in the river are places to cross, up to about 7 px wide.",{"box":[940,585,1310,1560]}),
("terraces",["decorator","reviewer"],"The three low terraces have a ledge along the stretch that people cannot climb and the game map draws. The open ends are on purpose: the walkable data lets people up there.",{"box":[715,1100,1145,1310]}),
("path-banks",["decorator","reviewer"],"The short free lines are banks beside the sunken paths, 1.5 yalms or more high. The game map draws the trail between them.",{"box":[735,610,1410,1345]}),
("outpost-house",["decorator"],"The outpost house has its outline as a built wall (wall-900), no room and no floor hole. If your landmark takes its place, keep to this outline. The watchtower at 1112,1030 is not drawn.",{"box":[1092,1024,1120,1052]}),
("white-ridge",["decorator","reviewer"],"The long thin shape south-east of the pond is the white ridge of the data, a solid barrier. The game map does not draw it.",{"box":[1300,1176,1350,1226]}),
("south-tunnel-end",["decorator","reviewer"],"The south tunnel is drawn as a covered way with an open end and no way beyond. The brief lists no exit there and the game map shows none.",{"box":[988,1540,1026,1562]}),
("davoi-way",["decorator","reviewer"],"The exit to Davoi lies in the middle of its valley. Past it the valley is drawn as the way beyond, down to where the game map ends it, so it has thin sides there. The two rows of posts in it are left out.",{"box":[840,1498,890,1580]}),
("exit-arrows",["decorator"],"In exits.json the arrow for La Theine Plateau points east, over the map. The road leaves to the west and the game map's arrow points west.",{"box":[520,1300,900,1430]}),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in n],open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Jugner Forest 104/0, cartographer, round r0

There were no remarks and no findings.

**How it was drawn.** The cliff line is measured from the height map: it runs where walkable ground turns steeper than about 38 degrees, smoothed and then simplified. Where it runs along a traced line it carries that line's id, so most of those count as moved. 278 of the 372 traced lines are left out. They are mostly second lines of the same cliff, edges of the terrain behind it, and strokes on the rock. They were not each looked at one by one.

**Drawn by choice**
- The land north of the lake is drawn as floor and closed at the north after the game map. No path reaches it.
- Three rows of fallen rocks beside the lake are wall lines, because the walkable data stops at them. They cut off the valley of the exit to King Ranperre's Tomb.
- The three terraces have ledges with open ends, where the data lets people up.
- The banks beside the sunken paths are short free lines. The game map does not draw them.
- The four tunnels are covered ways. Past each exit the way beyond goes as far as the game map draws it, or a short piece where it draws none.
- The white ridge south-east of the pond stands free; the others are part of the cliffs.

**Left out**
- Mushrooms, posts and small rocks, the watchtower, and the floor beyond the exits to La Theine Plateau and Batallia Downs past the end of the game map's road.
- Steps of about 1.5 to 1.8 yalms at the feet of the small hills: the hill's outline stands a few px inside them.

**Checks**
- `svgq reach` reports the exit to King Ranperre's Tomb and the north shore as cut off (the rocks), and the islet and the outpost house as islands. All four are meant.
- `svgq lint` reports 40 loose ends: the open ends of terraces and banks.
- `measure drops` still lists many drops, most of them on the cliff faces. 42 groups of low steps lie on the drawn floor more than 5 px from a line.

**Unsure**
- Whether the terraces can be climbed at their open ends: the steps there are about 1.5 yalms, at the limit of the data.
- What the south tunnel is for.
- Whether the short banks help or only add noise.
- The game map may sit a little off the data. By eye it fits well.
""")
