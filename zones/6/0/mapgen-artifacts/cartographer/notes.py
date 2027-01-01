import json
H=[
{"id":"crevasse-pit","for":["decorator","reviewer"],"text":"The crevasse in the north-west is drawn as a pit (W-12): its bottom is black in the 3D pictures, 7 to 9 yalms under the cave floor, and an unseen wall keeps people out of it. walkable.geojson and part of reachable.geojson have floor on its bottom; the simulated walker does not get there from the cave side. No red arrow and no water here.","applies_to":{"box":[552,408,936,602]}},
{"id":"unseen-wall-at-crevasse","for":["decorator","reviewer"],"text":"An unseen wall crosses the cave from (902,626) to (969,570), about 3 yalms before the rim of the crevasse, and stops people who come from the south-east. It has no line of its own: the closed outline of the pit already shuts the way, and a second line close beside it would read as a ledge. The strip of floor between the two is therefore drawn though nobody stands on it.","applies_to":{"box":[892,522,992,628]}},
{"id":"shelves-left-out","for":["decorator","reviewer"],"text":"Snow shelves beside the crevasse and rock shelves about 2 yalms and more above the tunnel floor are left as bare paper (F-05); the wall line runs along their foot. walkable.geojson has floor on them.","applies_to":{"box":[768,436,1136,1360]}},
{"id":"cave-ledge","for":["decorator","reviewer"],"text":"The ledge on the east side of the cave, about 2 yalms high, ends in the open on purpose: at its south end the ground slopes evenly down. The way back up is in the same cave, so no red arrow (E-09).","applies_to":{"box":[974,564,1016,652]}},
{"id":"exit-short-way","for":["decorator","reviewer"],"text":"The map's floor ends at exit z060 (x 1298), and 64 px of the way past it are in context. The tunnel's bend and its southern stretch, to y 1640, are left out on purpose (E-02).","applies_to":{"box":[1298,1408,1496,1644]}},
{"id":"no-passage-6-105","for":["decorator","reviewer"],"text":"The passage to 6/105 in the brief lies at (6201,-3111), far outside the map. None is drawn, and what svgq.py reach reports about it is no fault of the drawing."}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Bearclaw Pinnacle, 6/0, round r0

No remarks and no findings were open. There is no game map; shapes come from the texture and height maps and the 3D view.

## Drawn
- One natural tunnel from exit z060 to the cave in the north-west. Traced lines kept their ids, changed from built to natural; the missing edges are drawn by hand.
- The crevasse as a pit.
- A ledge about 2 yalms high on the east side of the cave.
- 64 px of the way past the exit.

## Left out on purpose
- The rest of the tunnel past the exit, with its three traced lines (wall-t36d51, wall-t5081a, wall-tc1563).
- wall-tc6bf8, wall-te8e36 and wall-t351f2: lines inside the crevasse or on its rim, replaced by the pit's outline.
- Shelves nobody gets onto; the wall runs along their foot.
- A line at the unseen wall before the crevasse; the pit's outline closes the way there.
- The passage to 6/105, which lies outside the map.

## Unsure
- Whether the crevasse should be drawn at its full length (380 px), or only the part near the cave.
- Whether people can get past the unseen wall in the game. The data says no; nobody has tried it.
- Small rises in the tunnel's bend at (1090, 1430) and (1155, 1410), 1.2 to 1.5 yalms and partly sloped, have no line.
""")
