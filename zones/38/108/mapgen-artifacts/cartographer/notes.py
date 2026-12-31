import json
P="(696,768) (792,768) (888,768) (1176,768) (1272,768) (1368,768); (696,864) (792,864) (1272,864) (1368,864); (696,992) (1368,992); (696,1088) (792,1088) (888,1088) (1176,1088) (1272,1088) (1368,1088); (696,1184) (792,1184) (888,1184) (984,1184) (1080,1184) (1176,1184) (1272,1184) (1368,1184); (984,1280) (1080,1280); (984,1376) (1080,1376); (984,1472) (1080,1472)"
isl=[400,470,1650,1584]
h=[
{"id":"no-exits","for":["decorator","reviewer"],"meant":True,"text":"The rim is closed all round on purpose: the data has no exit, passage or way off this island, and the 3D view shows open air on every side. What svgq.py reach calls an island is the whole map.","applies_to":{"box":isl}},
{"id":"rim-outside-unseen-wall","for":["reviewer"],"text":"The rim line follows the visible edge of the ground, with its ragged fringe evened out. The unseen walls of stops.geojson and both barriers (H-5, E-8) run just inside that edge, about 1.5 to 4 yalms. They have no line of their own: a second line that close beside the rim would read as a ledge. walkable.geojson runs past the ground in square steps; the floor does not follow it.","applies_to":{"box":isl}},
{"id":"pillars","for":["decorator","reviewer"],"text":"32 ruined stone pillars, each about 8 px square, stand on the floor. They are single posts people walk round (W-08), so they have no wall line and the floor runs on under them. They are the only things on the floor to find one's way by, so small landmarks may help. Read from the height map, middles in px: "+P+".","applies_to":{"box":[688,760,1376,1480]}},
{"id":"beams","for":["decorator","reviewer"],"text":"Broken beams lie across many pillars, 7 and 12 yalms up, and reach past the rim in places. Nobody gets onto them, so they are not drawn as bridges. All 26 traced lines are left out: they run round flat shadow pictures at the pillars' feet.","applies_to":{"box":isl}},
{"id":"tower-north","for":["decorator"],"text":"A great round tower with tall ruined piers beside it stands in the open air north of the island, its near side at about y 280, x 1024 (estimated from a 3D view straight down). Nothing joins it to the island. It is the strongest thing to take one's bearings by, if surroundings are wanted.","applies_to":{"box":[840,120,1210,290]}},
{"id":"other-islands","for":["decorator","reviewer"],"text":"The ground in the texture map south and east of the rim is other islands 20 to 40 yalms below, with no floor on this map. They are left out; the blue patches lie on them and are no water of this map.","applies_to":{"box":[520,950,1680,1610]}},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 38/108, round r0

There was no feedback and no open finding.

## Drawn
- One floor of natural ground and one closed natural line, the edge of the floating island. Both have the same points.
- The line comes from the edge measured on the height map, checked over the texture map. I smoothed off the fringe of the ground by script and reduced it to few points.

## Left out on purpose
- All 26 traced lines: they follow flat shadow pictures at the pillars' feet.
- The beams 7 and 12 yalms up: nobody gets onto them.
- Outlines of the 32 pillars: they are single posts of about 1 yalm. Their places are in the handoff.
- The unseen walls and the two barriers just inside the rim: the rim line stands for them.
- The other islands and the tower in the north: no way leads there.

## Unsure of
- People are stopped about 1.5 to 4 yalms inside the drawn rim. I drew the edge people see, not the unseen wall. An editor may prefer the other.
- Whether the pillars should show on the map, and how.
- How people arrive and leave: the data for this map has no exit, so none is drawn.
""")
