import json
r=['reviewer']; d=['decorator','reviewer']
H=[dict(id='closed-ruin',**{'for':d},text='No wall is open to the outside, on purpose. The map is a ruin that floats in the sky. The ways listed in the brief are confluxes standing on the floor, so none of them needs a way past the wall. The broken ends in the north, west and east have no exit and are closed with a line (E-01).',applies_to={'box':[555,185,1560,1855]}),
 dict(id='main-floor',**{'for':d},meant=True,text='All the walked floor is one piece, from the north ramp to the south arena. svgq reach calls it an island only because the data has no exit at a wall.',applies_to={'box':[555,185,1560,1855]})]
for n,b in {'nw':[555,350,980,418],'ne':[1130,350,1558,418],'w':[553,464,778,620],'e':[1334,464,1562,612],'ramp-w':[1008,200,1033,373],'ramp-e':[1079,188,1104,373],'bridge-w':[885,720,1033,890],'bridge-e':[1079,720,1240,890],'arc-w':[868,885,922,945],'arc-e':[1190,885,1245,945],'corner-w':[804,960,866,1032],'corner-e':[1246,960,1308,1032],'south-w':[1002,1487,1027,1621],'south-e':[1085,1487,1110,1621]}.items():
    H.append(dict(id='ledge-'+n,**{'for':d},meant=True,text='Narrow ledge outside the parapet, about 10 to 20 px wide. Nobody reaches it. It is drawn as floor, as the brief asks, with the full line at the parapet and a pale line at the outer edge.',applies_to={'box':b}))
H+=[dict(id='stairs',**{'for':['decorator']},text='Stairs seen in the pictures and left as plain floor: the west flight, x 560 to 660, y 414 to 466, up to the west; the east flight, x 1452 to 1552, up to the east; and the bridge to the south arena, x 1024 to 1088, y 1504 to 1600, down to the south. The north walkway, y 318 to 370, climbs about 4 yalms to the north; the height map shows it smooth, so it looks like a ramp.'),
 dict(id='towers',**{'for':d},text='Six closed squares on the parapets are the feet of towers, and the six small squares in the arenas are the feet of pillars. All are obstacles with bare paper inside, not holes.'),
 dict(id='gate',**{'for':d},text='The gate has a double door, _520, at y 1084 and is drawn open. South of it the way runs through a vault, drawn as plain floor with walls. The high walls of the gate building run on far to the west and east (y 1082 and 1182) with no floor between them. They are left out beyond the terrace, so the gate may need a landmark.',applies_to={'box':[1005,1064,1107,1210]}),
 dict(id='natural-patches',**{'for':d},text='The darker floor patches at the broken rims are earth with grass and bushes, among paving. The strip at the west rim of the south arena, x 902 to 920, is too narrow and has the paving colour.')]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Walk of Echoes, 182/0, round r0

There were no remarks and no findings.

## What I drew

- The north terrace with its ramp and two stairways, the half-round terrace, the gate, and the middle and south arenas, all joined by openings.
- Full lines where people are stopped: the inner side of the parapets, the gate walls and the broken rims. Built walls are straight; broken rims are uneven, also where paving reaches the edge.
- The narrow ledges outside the parapets, as floor with a pale outer line, since nobody gets there.
- Paving and earth in their two floor colours.

## Left out or moved on purpose

- Second lines on the parapets, small corner posts, and traced lines about 4 yalms under the floor.
- The two traced lines across the gate at door _520. The way is open there.
- The unseen wall at the north end of the ramp: the line stands at the broken edge, up to 15 px beyond it.
- The two long drops in the stops data cross the bridges at y 824 and y 1540. The floor passes over them without a step, so they have no line.
- The high walls of the gate building beyond the terrace, and the loose rocks in the sky.
- The two rocks beside the gate door (x 984 to 1024 and mirrored): the wall runs straight past them.

## Unsure

- Whether the outer ledges help, or whether the parapet line alone reads better.
- Whether the broken ends of the ramp and the two stairways should be closed. The data has no exit there.
- Whether the gate building should show more of its walls.
- There is no game map, so nothing could be compared with one.
''')
