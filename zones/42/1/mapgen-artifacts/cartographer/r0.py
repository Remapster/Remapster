import json
p="out/drawing.svg"; s=open(p).read()
a="L942,1080 L939,1094 L930,1100 L954,1108 Z"; assert s.count(a)==1
open(p,"w").write(s.replace(a,"L942,1080 L939,1094 L954,1108 Z"))
p="out/handoff.json"; h=json.load(open(p))
e=[x for x in h if x["id"]=="west-way-closed"][0]
e["text"]="The west way ends at its shut gate, wall-22 from (939, 1094) to (954, 1108), where the game map has its line too. As this is an alternate, nothing is drawn behind it (E-11, F002): no floor and no pale lines, though the data has walkable floor there and the original keeps the way pale. No exit or passage lies behind it, so it gets no label, arrow or decor. The data here has no door at the gate; whether it ever opens in the game is not known from it."
json.dump(h,open(p,"w"),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"floor-3, floor-4, wall-23 and wall-24 are taken out. wall-22 stays, joined to wall-t4663d at (939, 1094) and to wall-1 at (954, 1108). floor-2, the ring's floor, also reached past the gate to (930, 1100); it now ends on the gate's line. The handoff west-way-closed is brought up to date. I do not know that the gate opens in the game: neither this map's data nor the original's list of doors has a door there.","changed":["floor-2","floor-3","floor-4","wall-23","wall-24"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Report, 42/1, regeneration run, round r0

An alternate of 26/1. No remarks. What changed on master is kept, but for the ground behind the west gate, which F002 asks to leave out.

- **F002, west way, G-9:** fixed. The way ends at its shut gate. The floor and the pale walls behind it are gone, and the ring's floor, which reached a little past the gate, now ends on the gate's line.

Everything else is unchanged. From the earlier run, still so:

- **Row 1, K-10, south shop, and row 2, K-7, northeast shop:** taken out with their back rooms. The data has only the stub behind each door.
- **Row 3, H-9:** not drawn. It is the roof of a tunnel on the level below (map 42/2), not floor.

## Unsure

- **West gate:** it is shut in the 3D view and the game map has a line there, but the data does not say whether it ever opens for players. If it does, the way behind it has to come back.
- The shops' floor is missing from the data, though the brief's table names only their furniture.
""")
