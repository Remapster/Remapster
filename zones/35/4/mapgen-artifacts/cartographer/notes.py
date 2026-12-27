import json
halls={'north':([866,510,1090,642],[1080,552,1184,600],[1004,556,1044,596]),
'west':([446,894,578,1118],[488,800,536,904],[492,940,532,980]),
'east':([1470,802,1602,1026],[1512,1016,1560,1120],[1516,940,1556,980]),
'south-west':([702,1470,926,1602],[608,1512,712,1560],[748,1516,788,1556]),
'south-east':([1214,1470,1438,1602],[1120,1512,1224,1560],[1260,1516,1300,1556])}
o=[]
for h,(box,arm,mid) in halls.items():
    o+=[{"id":f"island-{h}","for":["decorator","reviewer"],"meant":True,"text":f"The {h} hall stands alone: the data has no exit, passage or floor joining it to the other halls. Its closed outline is no mistake.","applies_to":{"box":box}},
    {"id":f"one-arm-{h}","for":["decorator","reviewer"],"text":"The game map draws a second arm here. The data has no floor for it, so it is left out (F-04); the hall's wall is closed, with a shallow niche.","applies_to":{"box":arm}},
    {"id":f"middle-{h}","for":["decorator","reviewer"],"text":"Left as plain floor: a low ring, four pillars at its corners and a device in the centre. The game map draws a four-lobed shape here; it needs a landmark to make sense.","applies_to":{"box":mid}}]
o+=[{"id":"moats","for":["decorator","reviewer"],"text":"The brown bands in each hall are the sunken moat, about 3 yalm deep with no walkable floor, drawn as pits (W-12). The two gaps in each are ramps up to the raised middle (about 2.8 yalm): slopes, no stairs seen. The small bulges halfway along the moat's long sides are left out (W-07)."},
{"id":"arm-doors","for":["decorator","reviewer"],"text":"Each arm has two door plates, at the hall and halfway along. Both are openings on the walkable way, so nothing is drawn across. The six-sided room at the arm's end is floor with walls: the brief lists no rooms."}]
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 35/4, round r0

There were no remarks and no findings.

## Drawn
- Five halls of one shape, turned to fit: north, west, east, south-west, south-east. Each has an outer ring, a raised middle, one arm and a six-sided room. All of it is laid floor with built walls.
- The outlines follow the edge of the walkable floor. The traced lines square off the hall corners and break up at the six-sided rooms.
- The sunken moat in each hall is two pits (W-12), with a ramp between them at both ends.

## Left out on purpose
- The second arm the game map draws on each hall: the data has no floor there (F-04).
- The ring, pillars and device in each middle, and the ring in each six-sided room: things on the floor, for the decorator.
- Traced lines under the middle, the moat's small bulges, wall ornaments, and a widening of about 1 px in the outer half of each arm.

## Unsure
- The moat as a pit: it is only about 3 yalm deep and has a visible bottom. Nobody can walk there in the data, so W-12 fits best. The game map shows it as two plain lines.
- The missing second arms are the biggest difference from the game map. An editor may want to confirm it.
- How players get to each hall: the data shows no exit or passage, so none is drawn.
''')
rooms={'north':[872,557,906,595],'west':[493,1078,531,1112],'east':[1517,808,1555,842],'south-west':[886,1517,920,1555],'south-east':[1398,1517,1432,1555]}
for h,b in rooms.items():
    o.append({"id":f"arm-room-{h}","for":["surveyor","decorator","reviewer"],"text":"The six-sided room at the arm's end is drawn as plain floor, as on the game map and in the walkable outline. The pictures and 3D views show more: a ring about 2.4 yalm up, reached by a ramp from the arm, over an open shaft with lattice. In the north hall's room, 4 of the points probed in the band round the ring had no walkable floor on L0. If that band is truly open it may need a pit (W-12); it is only about 5 to 8 px wide. The ring suits a landmark.","applies_to":{"box":b}})
json.dump(o,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("The ring, pillars and device in each middle, and the ring in each six-sided room: things on the floor, for the decorator.","The ring, pillars and device in each middle, and the raised ring in each six-sided room: for the decorator.")
r+='''- The six-sided rooms: drawn as plain floor, as on the game map and in the walkable outline. In 3D there is an open shaft with lattice round the raised ring. In the north hall's room, which I probed, 4 points in that band had no walkable floor. The other four rooms look the same from above, but I did not probe them. The surveyor should say whether the band is floor or a pit.
- `svgq.py finish` still lists 60 drops without a line (20 of them with a line close by). They lie at the pillars of the middles and at the ring, rails and struts of the six-sided rooms. None is drawn.
'''
open('out/report.md','w').write(r)
