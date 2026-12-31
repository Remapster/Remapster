import json
D,R,S,E="decorator","reviewer","surveyor","editor"
b=lambda *a:{"box":list(a)}
h=[
{"id":"north-rim","for":[R,S],"text":"wall-1 closes the rim on the north. The cliff there is not in this map's trims or traced lines, as the cut gives it to map 282/0. The line is read by eye from mg view --of zone, straight down, and is good to about 1 yalm. The straight edge in the arena trim is the end of the data.","applies_to":b(700,530,1350,625)},
{"id":"lake-or-floor","for":[D,R,E],"text":"The lake is drawn as floor, because people walk on it at -1.4 yalm and the data marks no water. The pictures show the feet of the island and the rocks green, as if under water up to about -0.1 yalm. The island therefore has a light shore line (wall-8, data-landing) where people walk up from the lake. Question for the editor: does the lake show as water in the game? If yes, the decorator can fill it round the island up to the rim.","applies_to":b(476,536,1586,1540)},
{"id":"island-open","for":[R,D],"meant":True,"text":"The island is walked floor. People come up from the lake on the east and north, across the light shore line; the dark ledge on the west and south-west is the bank too steep to walk up. svgq reach counts the shore line as shut.","applies_to":b(910,920,1122,1072)},
{"id":"arena-no-exit","for":[R],"meant":True,"text":"The arena has no exit, so its rim is closed all round (T-06).","applies_to":b(470,530,1592,1545)},
{"id":"closed-rocks","for":[R],"text":"The rocks in the outer lake have closed outlines and no floor (F-05), though the floor data runs on under them. Their outlines are the feet on the lake bed. Rocks that touch share one outline: three at the north-east, two at the west. The four small pieces in the brief's table 'Floor nobody walks' lie under such rocks, so they are not drawn as floor. Two low ones, at (1408,792) and (1105,845), have a flank that measures under 45 degrees; they are closed so that all these rocks look the same.","applies_to":b(550,625,1540,1262)},
{"id":"rocks-by-island","for":[D,R],"text":"The two rocks south of the island, wall-9 and wall-10, are closed outlines with no floor, like all other rocks here, though one flank of each can be walked up. Three low rocks, at (1005,885), (875,1000) and (1072,1108), rise about 1.2 to 1.4 yalm and have no line; a small rock stencil at each shows them. The one at (1072,1108) lies only about 3 px from the foot of wall-9: keep its stencil clear of that line.","applies_to":b(855,870,1090,1195)}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: Mount Kamihr, 282/101, round r1

F001 is fixed: the two rocks south of the island were open ledges. They are now closed outlines on the measured foot of the rock (wall-9 and wall-10), with no floor inside. Nothing else in the drawing changed.

## Drawn

- The rim: one closed wall round the lake, with no opening, as the arena has no exit. It follows the foot of the cliff.
- The north part of the rim (wall-1) is read by eye from the 3D view of the whole zone, as this map's own geometry lacks that cliff.
- The south part (wall-2) follows the foot of the cliff in the height map. The traced lines there run higher up.
- The rocks in the outer lake, closed and without floor. Rocks that touch share one outline.
- The island: a ledge on its steep west and south-west bank, a light shore line on the rest, and a thin arch for the hill.
- Two rocks south of the island, closed like the others (wall-9, wall-10).

## Left out on purpose

- The square end of the floor data, and the lake corners behind the cliffs.
- The traced lines up on the snow slopes and on the tops of the rocks. The drops that svgq still lists are there too, or at the ends of the terrain.
- Three rocks by the island, about 1.2 to 1.4 yalm high. The decorator is asked for a small rock at each.

## Unsure

- Whether the lake is water in the game. It is drawn as floor, and the handoff asks the editor.
- The north rim, good to about 1 yalm.
- The rocks at (1408,792) and (1105,845). They are closed, but one flank of each may be walkable. The same goes for wall-9 and wall-10.
""")
