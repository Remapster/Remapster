import json
a,b=json.load(open("scratch/ids.json"))
json.dump([
{"id":"F001","reply":"fixed","text":"Each of the five teleporters is now a 20 by 20 px square with a circle of radius 6 in its middle, round the same middle as before, both rm-f-paper rm-s-building. The old circles are gone; the ids are now teleporter-*.base and teleporter-*.disc.","changed":a},
{"id":"F002","reply":"partly","text":"Each of the four halls now has its four rounded plinths and the column in the middle, all four halls alike. I cannot see 75/1 from this sandbox, so the shapes are traced from the texture here: plinths with corners of radius 7, their outer sides 30 px from the middle of the hall; a column of radius 5. They are on decorations, rm-f-paper rm-s-decoration. Please compare shape, size, class and drawing layer with plinth.* and hall-column on 75/1; if they differ, send me the path data and I take it over.","changed":b}],open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="teleporters-drawn":
        e["text"]="The five teleporters are drawn as a 20 by 20 px square with a disc of radius 6, as F001 asks. The game map does not draw them. They have no label, as nothing here gives a name to print."
h.append({"id":"plinths-traced","for":["reviewer"],"text":"The plinths and the column in the four great halls (F002) are traced from the texture of this map, not copied from 75/1, which the decorator cannot see. Their shape, class and drawing layer need a comparison with 75/1. The game map does not draw them. The large open floor ornament round the column is left out.","applies_to":{"box":[866,866,1182,1310]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Decorator, map 75/2, round r1

## Findings

- **F001, fixed**: the five teleporters are now a square of 20 by 20 px with a disc of radius 6.
- **F002, partly**: the four great halls have their four rounded plinths and the column in the middle. They are traced from the texture of this map, as 75/1 cannot be seen from here. Whether they match 75/1 exactly is still to be checked.

The cartographer's new round ends of the two north halls touch nothing of the decor.

## On the map

- **Stairs**: five flights, each about 4 yalms high, in the west, east, ring west, ring east and south corridors. Four treads each, 6 px apart, none on a grid line. Unchanged.
- **Water, names, exits**: none. The game map shows no water and no name but the title, and the brief lists no exits.
- **Left out**: the other floor ornaments, pillars and posts, and the rocks and towers outside the windows. The game map draws none of them.

## Unsure

- Whether the plinths and the column have the shape, class and drawing layer of those on 75/1.
- Whether players can drop onto the two window terraces. If so, each ledge needs a one-way arrow; there is none now.
""")
