import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ways, walls, stairs and heights agree with the data, and the way from the platform to Promyvion - Mea reads at once. One fault: Tahrongi Canyon is named twice for the same teleport, and the second leader runs out through the hall's wall."
d["new"]=[{"role":"decorator","cell":"H-11/c3","box":[960,1284,1318,1450],"ids":["teleport.tahrongi","teleport.teleporter:117"],"severity":"medium","category":"wrong",
"title":"Tahrongi Canyon is named twice for one teleport",
"text":"The finished map has two labels Tahrongi Canyon with two leaders, both from the disc at (1024,1412). teleport.tahrongi, from labels.json, stands in the hall at about (1052,1300). teleport.teleporter:117, from the list names in exits.json, stands outside the hall east of (1140,1434); its leader crosses ledge-tacde2 and then the hall's wall wall-t876f8 at about (1132,1430), two lines where N-11 allows one more than its own. It looks like two places, or like a way out through the east wall, which is closed there. Right: one name with one leader. The place in the hall is the better one: it keeps clear of all lines and its leader crosses only the platform's ledge. Give that label the id teleport.teleporter:117, so that it stands for the one from exits.json, and see in the preview that only one is left. If both still show, say so in the handoff for compose. svgq labels and leaders do not show the fault, as they read labels.json only. Also in: H-10, I-10, I-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 14/3, Hall of Transference

One finding: Tahrongi Canyon is named twice (decorator, medium). All 19 cells were looked at.

## Routes

- South platform to Promyvion - Mea: H-11, H-10, H-9, H-8, H-7, H-6, H-5, H-4. Down the short steps, through the hall, up the wide stairs, through door _0e2, along the corridor to the arrow. Open and clear all the way. Raised: the second Tahrongi Canyon and its leader through the east wall.
- Promyvion - Mea to Tahrongi Canyon: the same way back. The stage and its parapets read as closed to the hall, the stairs as the way down.
- Round the hall: G-9, G-10, G-11, H-12, I-11, I-10, I-9. The wall is closed all round and has no opening that is none. Pillars and columns read as solid.
- Side recesses: G-8 and I-8. Closed by a ledge to the hall. In the 3D view it is a rock step with no way up, as the handoff side-recesses says.

There is no game map to compare with.

## Cleared up

- stops.png colours the south platform as out of reach. The height map has steps there, rising by up to about 0.3 yalm per 2 px from 80.6 to 82.5 yalm, so it is drawn as reached.
- lint lists two loose ends of ledge-tacde2: they are the open foot of the platform's steps.
- doors lists _0e2, _0e7 and _0e8: see the words on H-8, H-9 and I-9.
- The stage lies about 5 yalms over the hall and has the same tone. One step of tone is 15 yalms, so that is as meant.

## Unsure

- Built or natural (W-01): in 3D the hall has uneven rock walls and a rough stone floor, but the corridor has the same stone, and stairs and vault are worked. I left it as built, with the handoff built-lines. An editor may see it otherwise.
- The grille door at y 608 in the corridor: whether it opens for players is not known (handoff corridor-door). Open is right if the exit lies behind it.
- Whether anybody gets into the side recesses. If not, their lines should be paler (F-03) or the ground bare paper (F-05).
- The hand-set markers for the teleporter (1027,1087) and the zone (1027,831) do not fit the brief's table of exits. The names follow the table.
""")
