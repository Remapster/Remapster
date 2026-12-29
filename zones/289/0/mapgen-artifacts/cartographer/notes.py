import json
sp=[["E-8",[684,996,700,1011]],["F-9",[739,1170,756,1188]],["F-6",[753,777,770,793]],["G-5",[902,671,917,686]],["I-5",[1131,671,1146,686]],["J-6",[1278,777,1295,793]],["J-9",[1292,1170,1309,1188]],["K-8",[1348,996,1364,1011]]]
h=[
{"id":"exits-closed","for":["decorator","reviewer"],"text":"All 23 exits of the original are gone here (rows 2 to 24 of the brief's table). Each way ends at a wall: no floor in context, no label, no arrow. In 3D a shut door or a blank face stands at the mouths looked at; behind it is only a dead chamber, so its walkable floor in the data is left out on purpose."},
{"id":"shrine-door","for":["decorator","reviewer"],"text":"The shrine door is shut in 3D. Floor in the data runs on inside to about y 1040, but nobody gets there: the wall stands at y 1081 on purpose.","applies_to":{"box":[1006,1038,1042,1090]}},
{"id":"spokes-stay","for":["decorator","reviewer"],"text":"The four spokes, the ring, its inner spokes and the two pipes stay with paler lines, as in the original: the game map of this zone draws them too, and nobody reached them in the original either. A wall now stands between each spoke and the islands. What reach reports there is meant.","applies_to":{"box":[764,790,1284,1108]},"meant":True},
{"id":"rubble-g6","for":["decorator","reviewer"],"text":"Row 1 (brk_01, brk_02 gone): the original drew none of that rubble and the floor runs on there, so nothing changed.","applies_to":{"box":[824,720,844,736]}},
{"id":"islands-by-teleport","for":["reviewer"],"text":"With no exits left, reach lists every island as cut off. The groups of islands are apart in the original too; people go between them by the portals."},
]
for c,b in sp: h.append({"id":f"alcove-{c.lower()}","for":["decorator","reviewer"],"text":"Under the terrace an open alcove about 7 px deep is left of the covered way to the gone exit. Three short faint lines show it, the last one at its shut end. No stairs or arrow belong here.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: 289/0, Escha - Ru'Aun, r0

There were no remarks and no findings. The map is an alternate of 130/0. Only the places in the brief's table changed.

## Changed

- **Mouths closed with a wall, the way behind taken out (15 exits)**: the five teleport towers (H-4, E-7, K-7, F-11, J-11), the Hall of the Gods' landing (H-12), the shrine (H-8), the four spokes (G-6, I-6, F-8, J-8), and the four doors in the terrace faces of the south islands (G-9, I-9, G-10, I-10).
- **Ways under the terraces shortened (8 exits)**: E-8, F-9, F-6, G-5, I-5, J-6, J-9, K-8. People can still walk about 7 px in under the terrace, up to the end of the alcove. That piece stays, with a covered line across its end.

## Left as it was

- **Row 1, G-6**: the missing rubble was never drawn.
- **Ring, spokes and pipes**: the game map of this zone still draws them, and nobody reached them in the original.
- **Everything else** is the original's.

## Unsure

- **Doors**: the 3D pictures show shut doors or blank faces. I looked at one or more of each kind and took the mirrored ones to be the same. They do not prove that a door never opens. No exit is listed, so all are drawn shut.
- **Spokes**: if E-11 is meant to cover scenery behind a closed door too, their floor and pale lines would have to go.
- **Height tone**: the middle island in the north-east (I-6) is darker than its twin in the north-west (G-6). It was so in the original's drawing, so it is not changed.
""")
