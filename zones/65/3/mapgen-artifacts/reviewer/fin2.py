import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The passages, the four houses, the two jar huts and the rock are put right. The two streams are drawn but do not show, because the floor lies over them: the cartographer has to cut them out. "
"The one-way arrow is still too big for its chamber, which only the editors can settle. Everything else is as sound as before.")
d['new']=[{"role":"cartographer","cell":"G-7/b4","box":[770,930,1175,1110],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"floor-1 hides the two streams: they must be cut out of it",
"text":"The decorator has drawn water.stream-west and water.stream-east for F006, but floor-1 lies over both and compose puts water under the floor, so the finished map still shows two dry courts. The texture shows both beds, and the walkable floor has a gap along them. Right: two holes in floor-1, exactly along the outlines the decorator gives in the handoff streams-need-floor-cut, with no wall or ledge along them, as the thin edge is the decorator's. floor-2 and floor-3, the plank bridges, stay whole above the east one. Both courts stay in one piece: people get round the east end of the west stream, near 920,978, and round the north end of the east one, near 1102,970. The ledges wall-31, wall-32, wall-35, wall-39 and wall-47 end blunt on the finished map, although they end in the open, because the hidden water edge counts as a line they meet; with the streams showing they meet it in fact, so leave them. Also in: F-7, F-8, G-8, I-8, I-9."}]
C=[("F001","open","The arrow has the same size: its head lies in the narrow tunnel south of the chamber, and its border still pales wall-57, wall-17, wall-18 and wall-25. With the anchor moved, its tail now starts a little past the edge of the map. It waits for the editors: a smaller size for narrow places, and a border that lies under the lines."),
("F002","fixed","The anchor is at 1347,1120, on wall-57."),
("F003","fixed","The new half circles cover the inside of all four houses; no floor shows between fill and line."),
("F004","fixed","floor-5 runs due west and floor-4 due north, and they meet at their faded ends near 704,800."),
("F005","fixed","All four ways past the passages have dashed sides on the finished map."),
("F006","open","The streams are drawn along the banks in the texture, but floor-1 hides both, so the finished map shows none. The decorator's part is done; it stays open until the cartographer has cut them out, which is a new finding of this review."),
("F007","fixed","Two small round rooms stand at 1115,955 and 1112,962, where the heights show the huts, each open at its door. I cannot see 65/1 from here, so I did not compare them with its pairs."),
("F008","fixed","All four are half circles 40 px wide with an outline and a ring, the round side to the court, and the terrace before each stays open. I cannot see 65/1 from here: whether the ring has the same size and place is for the zone review."),
("F009","fixed","The rock has the rock colour and two creases inside wall-tf2465. I cannot see 65/1 from here, so the creases are not compared with it.")]
d['changes']=[dict(id=a,status=b,why=c) for a,b,c in C]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
