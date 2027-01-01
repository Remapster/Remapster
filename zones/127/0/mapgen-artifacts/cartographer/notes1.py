import json
json.dump([
{"id":"F008","reply":"fixed","text":"Both halls are closed by a natural wall on the middle line of the crystal, measured between its two edges in the texture map: wall-17 in the west hall (the remark's chain-wall-1), 970,985 to 1130,1097, and wall-18 in the east hall (chain-wall-2), 1242,1135 over 1292,1148 and 1306,1148 to 1370,1135. The names chain-wall-1 and chain-wall-2 are refused by the check of the drawing, which takes only a kind and a number. wall-1, wall-t12180 (both ends), wall-tee0e1, the pale wall-2 and wall-3 and both ends of the boulder ledge-t0d5c0 now end on points of these lines. floor-1 and its hole for the boulder follow them, so no bare floor edge is left. wall-5 to wall-9 run up to the course of the north chains. The three handoffs are brought in line.","changed":["wall-17","wall-18","wall-1","wall-2","wall-3","wall-t12180","wall-tee0e1","ledge-t0d5c0","floor-1","wall-5","wall-6","wall-7","wall-8","wall-9"]},
{"id":"F006","reply":"fixed","text":"floor-5 has data-covered=\"no\". In the preview both sides go on solid past the exit and fade out at the open end. The 3D view from 1595,1120 to the east shows the rock roof and no gate. wall-12 to wall-15 stay dashed.","changed":["floor-5"]}
],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
DR=["decorator","reviewer"]
W17="970,985 979,997 991,1008 1006,1017 1010,1021 1020,1031 1030,1039 1040,1044 1052,1048 1061,1054 1074,1064 1083,1071 1096,1076 1109,1082 1117,1087 1130,1097"
W18="1242,1135 1256,1135 1268,1139 1282,1145 1292,1148 1306,1148 1320,1147 1332,1145 1344,1140 1356,1136 1365,1135 1370,1135"
h['crystal-foot-open']={"id":"crystal-foot-open","for":DR,"applies_to":{"box":[966,980,1134,1108]},"text":"West hall (crystal-chain-walls): wall-17 is the remark's chain-wall-1, as the drawing takes no such name. It closes the hall on the middle line of the crystal, and the chain lies exactly on it, by these points: "+W17+". The hall walls, the pale wall-2 and the boulder end on it; nothing is open any more. Its two ends, 970,985 to 979,997 and 1117,1087 to 1130,1097, stick out into the rock on purpose, as far as the crystal does: the chain is to cover them."}
h['crystal-foot-open-east']={"id":"crystal-foot-open-east","for":DR,"applies_to":{"box":[1238,1120,1374,1160]},"text":"East hall: wall-18 is the remark's chain-wall-2, on the middle line of the crystal, by these points: "+W18+". The hall walls and the pale wall-3 end on it at 1256,1135 and 1365,1135. Its short ends past these two points stick out into the rock on purpose, under the chain."}
h['boulder-at-crystal']={"id":"boulder-at-crystal","for":DR,"applies_to":{"box":[994,1019,1022,1043]},"text":"The outline of the boulder ledge-t0d5c0 now ends on wall-17 at 1010,1021 and 1020,1031, as crystal-chain-walls asks, and its hole in floor-1 closes along that wall. The rock itself is shorter, about 996,1030 to 1012,1041: the outline is drawn longer on purpose, to reach the middle line."}
h['behind-crystals']={"id":"behind-crystals","for":DR,"meant":True,"applies_to":{"box":[978,994,1064,1056]},"text":"The cave floor behind the west hall's crystal is out of reach, closed off by wall-17. It is drawn as floor, and its wall-2 is at half opacity on purpose. A sliver of cave at 1100,1070, behind the crystal, is left out."}
h['behind-crystal-east']={"id":"behind-crystal-east","for":DR,"meant":True,"applies_to":{"box":[1254,1120,1368,1150]},"text":"The same in the east hall: cave floor nobody reaches, closed off by wall-18, its wall-3 at half opacity on purpose."}
h['high-ground-lines']['text']="The half-opacity lines round the plateau (wall-5 to wall-11) are the cliffs of the high ground the game map hatches, read from a 3D view of the uncut geometry. Nobody gets there, so they have no floor. The texture map does not show them. They run up to the two north chains and get no wall there (crystal-chain-walls): wall-5 and wall-6 meet at 462,869, wall-6 and wall-7 at 547,851, wall-7 and wall-8 at 680,845, wall-8 and wall-9 at 796,846. The chains should pass over these four points."
json.dump(list(h.values()),open(p,'w'),indent=2)
open('out/report.md','w').write("""# Cartographer, 127/0, round r1 (regeneration ticket)

## This round

- crystal-chain-walls and F008: each hall is closed by one natural wall on the middle line of its crystal, wall-17 in the west and wall-18 in the east. They are the remark's chain-wall-1 and chain-wall-2: the drawing's check refuses those names. The hall walls, the pale walls behind and the boulder in H-8 end on them, and the floor edge follows.
- The cliff lines wall-5 to wall-9 run up to the course of the two north chains, which get no wall.
- F006: the sides of the way past the Qufim Island exit are solid and fade out, as it lies in a cave.

## Round r0, unchanged

- F005: the trunk in F-7 is wall-16, with no floor inside; wall-4 bends round it.
- ticket-2026-12-31: bare paper in the four boulders, by holes in floor-1.

## Checks

- lint: 6 loose ends. Four are the ends of wall-17 and wall-18 in the rock, which the chains are to cover; two are the far cliffs, as before.
- reach: the exit is reachable. It names two islands, the cave floor behind the crystals, which nobody reaches: meant, and in the handoff.
- drops: the same three short ones as in r0, not looked at closely.

## Unsure of

- The boulder in H-8 is drawn about 10 px longer than the rock, so that it reaches the middle line of the crystal as the remark asks.
- My preview has no chains, so I could not see whether they cover the wall ends in the rock, nor whether the north chains pass over the points where the cliff lines meet. F007 says the north-west one may lie farther out than the remark's "about".
- From earlier: where the covered ways begin and end in the east, and the far cliffs, read by eye, may be a few px off.
""")
