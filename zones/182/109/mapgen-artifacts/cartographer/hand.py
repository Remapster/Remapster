import json
A=lambda *b:{"box":list(b)}
D,R,E="decorator","reviewer","editor"
h=[
{"id":"closed-rim","for":[D,R],"meant":True,"text":"The rim has no opening on purpose (T-06). The one exit of the brief is set by hand at the conflux, inside the arena, and no way leads out on foot. The arena is therefore an island for svgq.py reach.","applies_to":A(660,590,1290,1372)},
{"id":"parapet-inner-face","for":[D,R],"text":"The wall line runs along the inner face of the parapet. The narrow rock rim outside it is left out all round, also along the west stair and the south-west hall, where walkable.geojson counts it as floor. No way over the parapet was found. The spires on the rim lie outside the line.","applies_to":A(660,590,1290,1372)},
{"id":"broken-ends","for":[D,R],"text":"The north arm, the west arm and the north-east arm of the south-east hall break off in the air. Each is closed with an uneven line, as neither an exit nor a passage is there (E-01).","applies_to":A(660,590,1290,1245)},
{"id":"earth-patches","for":[D,R],"text":"Five patches of earth with shrubs and trees are natural floor on the paving: middles about (1020,824), (1090,768), (1210,932), (1250,864) and (1172,1335). They are walkable and have no line but at the broken edges. In this map's colours they come out close to the bare paper, so the three inside could be taken for holes until plants stand on them.","applies_to":A(966,748,1284,1369)},
{"id":"pillars","for":[D,R],"text":"The small square in the middle of each south hall is a tall carved pillar, about 3 yalms wide. It has a closed outline and no floor inside. It is no pit.","applies_to":A(819,1287,1213,1297)},
{"id":"stairs-west","for":[D],"text":"Stairs, 18 yalms down to the south, steps from about y 1043 to 1158. The same flight stands on the east side, x 1131 to 1157.","applies_to":A(875,1043,901,1158)},
{"id":"stairs-east","for":[D],"text":"Stairs, 18 yalms down to the south, the twin of the west flight.","applies_to":A(1131,1043,1157,1158)},
{"id":"stairs-broken-west","for":[D],"text":"Top of a broken stair going down to the west, steps from about x 687 to the broken end.","applies_to":A(667,1215,687,1241)},
{"id":"stairs-broken-east","for":[D],"text":"Top of a broken stair going down to the north, steps from about y 1157 to the broken end.","applies_to":A(1259,1134,1285,1157)},
{"id":"ramps","for":[D],"text":"The ways from the terrace down to both wings and up the north arm are smooth paved ramps without steps. An arch stands over the north arm at about y 646.","applies_to":A(840,590,1194,896)},
{"id":"scenery-left-out","for":[D,R],"text":"The ruins to the west and east, the grass islands and the loose rocks hang in the air and nobody reaches them. They are left out, with all their traced lines (T-06: nothing round the arena). The corner of the grass island that sticks through the west wing's paving is left out too, as the surveyor asked."}
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/replies.json','w').write('[]\n')
open('out/report.md','w').write('''# Walk of Echoes 182/109, r0

There were no remarks and no findings.

## Drawn
- One closed arena on level 0: north arm, terrace, two round wings, two long stairs, two south halls with their broken arms.
- Walls stand on the inner face of the parapet, straight. The gaps in the traced lines are closed.
- Uneven lines close the places where the paving is broken off: the three arm ends, the north-east of the east wing and the south-west corner of the south-east hall. The last two follow the unseen walls of `stops.geojson`.
- Five patches of earth are natural floor. The two pillars in the south halls have closed outlines.

## Moved or left out on purpose
- The rock rim outside the parapet, also where the floor data counts it as reached.
- The ruins, grass islands and loose rocks round the arena, and the grass corner in the west wing.
- The drops that `finish` still lists beside walked floor: those I looked at are shrubs on the earth patches and the spires on the rim. I did not go through the whole list one by one.

## Unsure
- There is no game map, so nothing confirms how much scenery to show. I show none.
- In this map's colours the natural floor is close to the bare paper. The three patches inside the arena may read as holes until plants stand on them.
- The rim is closed although the brief has an exit at the conflux. That point is set by hand and lies inside the arena.
''')
