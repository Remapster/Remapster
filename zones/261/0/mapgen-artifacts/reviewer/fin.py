import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, clearings, beaches and coast follow the ground and the game map; every exit is open, and nothing crosses a way. Two things need the decorator: the trees on the two mounds hide the narrow ways round them, and the sea's name has the lettering of a lake."
d['new']=[
{"role":"decorator","cell":"G-10/a3","box":[707,1180,893,1331],"ids":["mound-tree-west","mound-tree-south"],"severity":"medium","category":"readability",
 "title":"The trees on the two mounds hide the ways round them",
 "text":"The crown of mound-tree-south covers the way along the north side of its mound, from about (842, 1285) to (888, 1316), with the walls on both sides of it. The crown of mound-tree-west covers the ways on both sides of its mound at about (722, 1197) and (752, 1202). `svgq.py reach` lists the same three spots. People walk round both mounds, and the game map shows both rings open, with no tree on them; here each ring looks blocked by a tree. Right is: the whole ring of floor and both of its walls show round wall-22 and wall-17. The crown is about 57 px wide and the mounds only about 33 px, so moving it is not enough. Use a smaller stencil that stays inside the closed outline, or leave the mound empty as the game map does. Also in: F-9, F-10, G-10/b3."},
{"role":"decorator","cell":"L-9/c1","box":[1540,1103,1664,1133],"ids":["water.senroh-sea"],"severity":"medium","category":"design",
 "title":"Senroh Sea is lettered like a lake, not like a sea",
 "text":"The label has the type water_name, so it stands in small light italic. N-14 gives the name of a sea wide, spaced capitals, and its sheet shows italic on a sea as wrong. Right is: type sea. The note says position and type come from water-names.json, a file I do not have. N-14 lets a given name keep its position and line breaks, but says nothing of its type. So keep the middle at (1602, 1116) and any line breaks given there; if it gives none, put each word on a line of its own. Then check with `svgq.py labels --full` that no horizontal grid line runs through a word (the nearest are y 1088 and y 1216), and move the name as little as that needs."},
{"role":"compose","cell":"K-10/a2","box":[1321,1259,1403,1314],"ids":["wall-26"],"severity":"low","category":"readability",
 "title":"The south coast is pale along its whole length",
 "text":"wall-26 is drawn pale nearly from its start at the beach, about (1325, 1260), to its open end at (1402, 1313), and the water beside it is lighter than at the other headlands. The end is meant to be open, as the data stops there, but the fade takes the whole stretch and not just the end. The game map draws this coast as clearly as the rest. Right is: full strength from the beach on, fading only near (1402, 1313)."}]
d['coverage']['K-10']="south coast ends open at 1402,1313 as the handoff says, but it is pale from its start on (finding for compose); no hard edge to the water"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Ceizak Battlegrounds (261/0)

The floorplan is sound. All 44 cells were looked at. The ways follow the trodden ground in the texture, and all six exits are open.
Three findings: two medium for the decorator (the mound trees, the sea's name) and one low for compose (the pale south coast).

## What I am unsure of

- **Senroh Sea.** The label's note says its type comes from water-names.json, which is not in my folder. If that file gives `water_name` for a sea, the file should be put right too, or other maps will get the same lettering.
- **The pale south coast.** I judged the picture and did not find out which step of compose makes the fade. It may be meant for an open end.
- **The trees on the mounds.** They are real in the game, but the game map does not draw them. Whether a small tree or none is better is open; the ways must show.

## Looked at and left

- lint: the loose ends of wall-23 and wall-26 are where the data ends.
- doors: the five with no line stand in open ways, at the rieve barriers and in the clearing before Western Adoulin.
- drops: the tallest are the trunk and islet in the south bay and the dead tree in the north bay, left out on purpose, and the foot of the giant tree. I looked at the tallest and at those round the three bays, not at each of the 1337. The rest of what I saw are upper terraces of the banks, behind the drawn walls. The ways slope down to the beaches with no drop across them.
- decor-check: the two gate towers stand on the wall ends on purpose; the way between them is open.
- The three labels for Yahse Hunting Grounds follow E-05, as the ways lie more than 160 px apart.
""")
