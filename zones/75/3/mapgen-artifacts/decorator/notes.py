import json
halls=["north-hall","west-hall","east-hall","south-hall"]
t=[f"teleporter-{n}.{k}" for n in ("nw","ne","w","e","sw","se") for k in ("base","disc")]
p=[f"{h}.{k}" for h in halls for k in ("plinth.nw","plinth.ne","plinth.sw","plinth.se","column")]
json.dump([
{"id":"F002","reply":"fixed","text":"Drew all six platforms at the positions given: a 20 by 20 px square, rm-f-paper rm-s-building, with a circle of radius 6 in its middle. The disc has the same two classes; the finding names none for it.","changed":t},
{"id":"F003","reply":"fixed","text":"Drew four rounded plinths and the middle column in each of the four halls. The files of 75/1 are not in my sandbox, so I traced the shapes from the texture and height maps of this map: each plinth reaches from 7 to 30 px from the middle of the hall, both ways, with corners of radius 7, and the column has radius 3. The class is my choice: rm-f-paper rm-s-decoration, on decorations. Please compare shape, column size and class with 75/1.","changed":p}],open("out/replies.json","w"),indent=1)
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="teleporters-not-drawn"]
h=[e for e in h if e["id"]!="plinths-traced-here"]
h.append({"id":"plinths-traced-here","for":["reviewer"],"text":"The plinths and columns of the four halls are traced from this map's own texture and height maps, as the drawing of 75/1 is not in the decorator's sandbox. Outline class (rm-s-decoration) and column radius (3 px) may differ from 75/1. The game map draws neither these nor the teleporter platforms; findings F002 and F003 ask for them.","applies_to":{"box":[768,704,1280,1312]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report, map 75/3, round r1

- **F002**: fixed. The six teleporter platforms are drawn, each a square of 20 px with a disc of radius 6.
- **F003**: fixed. Each of the four halls has its four rounded plinths and the column in the middle.
- **Floorplan**: the new cross of walls in the middle chamber touches nothing of the decor.
- **From r0, unchanged**: the two flights of stairs beside the middle chamber. No water and no labels: the game map has none, and there are no exits.

Unsure: whether the plinths and columns match 75/1 exactly. Its drawing is not in this sandbox, so they are traced from this map's own texture and height maps, and their class is my choice.
""")
