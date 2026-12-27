import json
h=[
{"id":"wall-foot","for":["decorator","reviewer"],"text":"The walls stand at the foot of the rock, not on the outer traced lines. Along the chambers a step of about 3.5 yalms goes up to a shelf 3 to 5 yalms wide; the shelf is rock wall, as the surveyor says, and the game map draws its wall at the foot too. So walkable.geojson and the traced lines reach up to about 20 px further out, and drops are reported outside the walls.","applies_to":{"box":[740,767,1450,1260]}},
{"id":"hollows","for":["decorator","reviewer"],"text":"The dark hollows in the chambers (2 to 3 yalms deep) and the small ones in the tunnels have no line and no pit mark: the walkable floor runs over them and the game map draws none. drops lists their edges; they are left out on purpose.","applies_to":{"box":[765,825,1435,1245]}},
{"id":"brown-patch-southwest","for":["decorator","reviewer"],"text":"The game map has a brown patch in this corner, about 890,1215 to 920,1265. The data has a hollow here, 882,1213 to 909,1233, about 3.5 yalms deep, with walkable floor over it. The floor is left plain: a landmark for the decorator to judge.","applies_to":{"box":[880,1210,920,1265]}},
{"id":"brown-patch-east","for":["decorator","reviewer"],"text":"The game map has a second brown patch here, and the data the same kind of hollow, 1394,1199 to 1423,1219. The floor is left plain: a landmark for the decorator to judge, like the one in the southwest corner.","applies_to":{"box":[1392,1186,1434,1222]}},
{"id":"jungle-way","for":["decorator","reviewer"],"text":"Past the zone line to Yhoator Jungle the way is drawn 41 px straight south and fades, as on the game map. The bend and the piece going east to x 1472 lie past the exit and are left out on purpose.","applies_to":{"box":[1365,1293,1472,1392]}},
{"id":"door-5p4","for":["decorator","reviewer"],"text":"Door _5p4 has no floor on this map, so there is no opening to draw.","applies_to":{"box":[1008,304,1040,336]}},
{"id":"game-map-shift","for":["decorator","reviewer"],"text":"The game map lies roughly 5 to 15 px right of and below the data in most places. The drawing follows the data.","applies_to":{"box":[740,728,1450,1334]}},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 205/4, r0

No remarks and no findings were open.

## Drawn
- One floor (natural ground) for the three chambers and the tunnels between them, natural walls all round.
- Open at the two passages to 205/2, the passage to 205/16 and the exit to Yhoator Jungle, each with a short way past it.

## Moved or left out on purpose
- The chamber walls stand at the foot of the rock, up to about 20 px inside the traced lines. The shelf above the step of about 3.5 yalms is rock wall; the game map draws the wall at the foot too.
- Traced lines keep their ids where they were moved. Gaps along the tunnels are closed with lines of my own.
- The hollows in the floor have no line: the walkable floor runs over them and the game map draws none.
- The small upper-level pieces P55 to P143 are slivers beside or over hollows, not bridges: not drawn.
- The data's bend past the Yhoator Jungle exit is left out. Door _5p4 has no floor here.

## Unsure of
- What the hollows are in the game. Two of them lie where the game map has a brown patch, at about 895,1224 and 1408,1206; the decorator may want a landmark there.
- The slope of the rock is gradual in some corners, so the wall there could stand a few px further out.
- How the ways past the passages bend: their direction is taken from the game map, not measured on the next map.

## Checks
- lint and reach find nothing. doors names only _5p4. The drops left are the hollows and the rock outside the walls.
''')
