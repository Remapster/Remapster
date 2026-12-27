import json
c=[("F001","wall-110, wall-111 and wall-112 have full strength; the way at (576, 1056) is now as open as on map 1 at (1088, 1184)"),
("F002","all four pillars have full strength, like the walls of their rooms and the other three"),
("F003","both octagons are gone, with plain floor under the pillars"),
("F004","both pillars are circles of the same size and style as on map 2"),
("F005","the hall's middle channel has its four step lines, and the canal ends have their lines as on map 2"),
("F006","the north and south tunnels, their round rooms and the canal beds have the same shade as on map 1, and the ways at (832, 800) and (768, 992) match on both maps. The west tunnels stay plain because the floor data leaves them out; map 1's piece of that way is plain too, so the two maps agree there. The finding for data on map 169/2 carries the rest")]
json.dump({"format":"remapster-review-delta/1","summary":"The two maps fit together. All four passages are open on both, at the same places and in the same strength. Pillars, step lines and the tone of the tunnels now agree. Only the west tunnels of map 2 keep a plain tone, for want of floor data; the map's own finding for data has that.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in c]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, Toraimarai Canal

Both maps changed and were looked at again whole, with the passages from both sides. All six findings are fixed; there is no new one.

## Unsure

- **The west tunnels of map 2** are now drawn as reached. That rests on the 3D view: an open arch and level floor. The floor data still leaves them out, and a barrier that cannot be seen would not show. A walk in the game from map 1 at (1088, 1184) would settle it.
- **Their tone** is plain, though they lie as low as the darker tunnels. The likely cause is the missing floor data. It is with the editors, as a finding for data on map 169/2.
""")
