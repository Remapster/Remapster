import json
A=["decorator","reviewer"]
h=[
{"id":"passage-shaft","for":A,"text":"The corridor's west end is the passage to map 276/0: open wall at x 1156, and 32 px of its floor past it on context. The middle of the way is y 1064; the brief's two points at y 1052 and 1056 are on the sill beside it, so reach misses them by a few px.","applies_to":{"box":[1120,1050,1164,1078]},"meant":True},
{"id":"centre-island","for":["reviewer"],"text":"These corridors join no other part of this map: people come in by the passage to 276/0. svgq reach lists them as an island only because its passage points lie beside the way.","applies_to":{"box":[1120,970,1496,1220]},"meant":True},
{"id":"central-square","for":["decorator","reviewer"],"text":"The game map draws a large thin square, about (1012, 996) to (1160, 1140), for the great central shaft. It is no floor of this map, so the floorplan has nothing there. A thin outline would be the decorator's to add; the passage ends at its east side.","applies_to":{"box":[1008,992,1164,1144]}},
{"id":"door-7oc","for":["reviewer"],"text":"Door _7oc stands across a corridor narrower than the door's box (12 against 19 px). The corridor runs through it open; svgq doors calls its two side walls 'wall through'.","applies_to":{"box":[1356,988,1376,1012]}},
{"id":"door-bars","for":A,"text":"The thin bars across the map at the five doors are the slots for the door leaves. They are left out on purpose; at the four double chambers the doorway is the narrow waist, 20 px wide.","applies_to":{"box":[716,692,1452,1432]}},
*[{"id":"separate-part-"+n,"for":A,"text":"One of the six parts of this map. This map's data has no walked way from it to the others, and the game map draws it apart too. It has full-strength lines, as nothing says players cannot reach it.","applies_to":{"box":b},"meant":True} for n,b in [("north",[480,456,1692,1156]),("west",[422,978,664,1334]),("southwest",[604,1226,1112,1668]),("south",[1120,1298,1240,1604]),("southeast",[1244,1226,1692,1672])]],
{"id":"gate-ends","for":A,"text":"Four corridors end in a small flared head, at (528, 936), (444, 1300), (636, 1492) and (1448, 1320). A stone gate frame stands there. The brief lists no exit or passage at them, so they are closed, as on the game map.","applies_to":{"box":[426,916,1456,1500]}},
{"id":"red-plates","for":["decorator"],"text":"The dark red diamonds in the six small end chambers are level plates, drawn as plain floor: no pit and no hole.","applies_to":{"box":[480,584,1688,1544]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# 276/2 Ra'Kaznar Inner Court, cartographer, r0

There were no remarks and no findings.

## What I drew
- Six separate parts, each one floor with its walls. All ground is laid stone, so all lines are built and straight.
- The zone repeats a few shapes: halls, chambers, square end rooms, small end chambers and corridors. I measured one of each from the data and drew every one the same, on whole px. They match the walkable floor to about 3 px and sit on the game map's lines.
- The floor behind the doors is street, not rooms: people walk on through it and the game map draws it that way.
- The passage to 276/0 is open, with 32 px of floor past it.
- Height tones: lowest -156, main -100, highest -36. With the values worked out by mapgen, the chamber at (1052, 712) lay right on a border between two shades and came out in patches.

## Left out on purpose
- The bars at the five doors, the pillar tops and feet, the carved stones and the loose scenery, as the surveyor says.
- Nubs of 2 px at the halls' sides and the small lamps along the corridors. The small end chambers are plain diamonds, as on the game map; the data has notches about 2 yalms deep.
- The large thin square of the game map: it is the central shaft, not floor. See the handoff.
- The walls are new lines round each part, so no traced ids are kept. The traced lines with nothing drawn along them are mostly pillars, door bars and pieces inside the chambers, where the height map shows no drop.

## Unsure
- Whether the four corridors with a gate frame at their end lead anywhere. The data lists no way on, so they are closed.
- Whether the editors want the thin square of the central shaft.
- The nubs on the square end rooms have their true size, smaller than on the game map.
''')
