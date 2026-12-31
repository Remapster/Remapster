import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, gateways, ledges and corridors are true to the data and easy to follow, and the gates checked in 3D are rightly shut. One fault: the rim round both shafts looks like a free way round the pit, though five supports stand across it in each."
d['new']=[{"role":"cartographer","cell":"G-11/a4","box":[774,1322,954,1478],"ids":["floor-6","wall-t5264b","wall-2","floor-8","wall-1","wall-5"],
"severity":"medium","category":"missing","title":"The supports that close the rim round both shafts are not drawn",
"text":"The rim between the outer wall and the pit is drawn as one free way all round. In the data five supports stand across it in each shaft, from the outer wall to the pit edge, so nobody can walk round. West shaft, middles about (813,1425), (915,1425), (797,1357), (931,1357) and (864,1465); east shaft the same, 320 px further east. How I can tell: at the first two walkable.geojson and reachable.geojson both have a gap of about 12 px over the whole width, and the height map has nothing there. At the other three the foot of the beam stands over 3 yalms above the rim (at y 1462: -74.2 to -70.9 at x 861, and back at x 867), though the walkable floor runs across it. mg view from (845,1465), yaw 90, shows a thick pillar from the rim upwards. W-07 lets small nooks in a wall go, but these take the whole width of a way. Right would be: each support stands across the rim as a closed built outline from the outer wall to the pit edge, with no floor inside. The pieces of rim that nobody can then reach get data-unreached on their walls (F-03). If you find that a piece can still be reached, say how in the handoff shaft-rim. Also in: F-11, I-11, J-11."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 37/0 (Temenos)

One finding (medium, cartographer): the supports across the rim of both shafts are missing.

## Routes

- West platform to the north-west hall: G-11, G-10, G-9, G-8, G-7, G-6. Clear: rails, three gateways in line, the ramp between two ledges.
- North-west hall, upper way to the lower floor: G-6, G-5, F-6. Both ramps read as gaps between the ledges.
- North-west hall to the north-east hall: G-6, H-6, I-6. Clear.
- North-east hall to the south-east hall: I-6, I-7, I-8. Clear.
- South-east hall to the east chamber: I-8, J-8. Clear; the chamber is a dead end in the data too.
- South-east hall to the south-west hall: I-8, H-8, G-8. Clear.
- South-east hall to the east platform: I-9, I-10, I-11. Clear.
- Round the pits: G-11, F-11 and I-11, J-11. Raised: the map shows a free way round, the data has supports across it.
- The shut ends at 1184,566, 1342,724 and 706,1044: a door panel stands in each in 3D. So it does in the two south bays I looked at from 960,724 and 960,1044. The other bays I judged by the texture and height maps only.

There is no game map, so nothing was compared with one.

## Unsure

- Whether people can fall into the pits. The data has an invisible floor in each (-78 west, -94 east) and no unseen wall at the edge. If people can drop in and walk on below, they are holes (W-11), not pits. An editor would have to try it in the game.
- Whether people can step onto the sloping rim at all. I took it as floor, as the reachable data does.
- Whether the shut gates ever open in the game. The data has no door or exit at them.
''')
