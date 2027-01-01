import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map reads well: one way in from Ru'Aun Gardens, a straight corridor with two short flights of steps, and the round arena with its stage and three pillars. Walls, openings, exit and steps agree with the heights and the texture. Only one blemish: the corridor keeps every small pier as a jog."
d['new']=[{"role":"cartographer","cell":"G-8/c4","box":[415,923,1307,1293],
"ids":["wall-tc895c","wall-tf8c45","wall-1","wall-t02749"],
"severity":"low","category":"design","title":"Twelve pier jogs of half a yalm in the corridor walls",
"text":"The corridor walls step in and out at six pairs of piers, for example at (905,1056) to (934,1056) in the north wall and (928,1126) to (957,1126) in the south wall. Each jog is about 9 px (0.5 yalm) deep and 27 px (1.5 yalm) wide. W-07 wants built walls long and straight and lets a bump under 1.5 yalms deep or 2 yalms wide go. Right would be each wall straight along the line of the bays, north from (441,1207) to (1281,934) and on to the arena corner (1316,923), south from (467,1285) to (1281,1021) and on to the corner (1341,1001), with floor-1 along the same lines. The narrowing at the west door, (384,1226) to (388,1237) and (406,1292) to (410,1304), stays: it is the door's true width. Also in: C-9, C-10, D-9, D-10, E-9, E-10, F-9, G-9, H-8, I-8, J-7, J-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 180/102, La'Loff Amphitheater

All 25 cells looked at. One finding, low, for the cartographer: the pier jogs of the corridor (W-07).
lint, reach, doors, drops, labels, leaders and decor-check are clear.

## Routes

- Ru'Aun Gardens (z502) to the arena: C-10, D-9, E-9, F-9, G-8, H-8, I-8, J-8, K-7. Open all the way; both flights of steps read as steps. Raised: the pier jogs.
- Round the arena: K-7, K-6, L-6, L-7, M-7, L-8, K-8 and back. The rim is closed, and there is floor between each pillar and the stage. The stage edge is lighter than a wall, and the steps show the way up. Nothing raised.
- Arena back to Ru'Aun Gardens: the way fades out at the west door, with its arrow and name beside it. Nothing raised.

## Handoffs judged

- Exit at the west door instead of the data's position: agreed. The door closes the corridor's end, and (580,1205) lies on open floor inside it.
- Pillars closed, moulding tops left out, walls at the foot of the base moulding: agreed, by the height map.
- More step lines than steps: agreed, F-08 asks for lines 4 to 6 px apart.

## Unsure

- The stage is only 0.4 yalm high, and there is no game map that draws it. W-05 gives a low stage a line only where the game map has one. I left it: it is a thin landmark line, true to the data, and the arena's one feature.
- The pier jogs are real and mark the arches. W-07 says such bumps "can go", so an editor may prefer to keep them.
- The title's second line says "Map #3 - Northeast Entrance". It comes from zone.json; nothing in this folder can confirm it.
- With no game map, shapes were judged by the heights and the texture alone.
""")
