import json
H=[
{"id":"no-water","for":["reviewer"],"text":"No water is drawn, on purpose. The game map shows none, and the canal bed is bare, dry stone in the pictures and in 3D. The data flags water only at three small spots under the small bridges, on the same plain bed.","applies_to":{"box":[840,725,1344,1202]}},
{"id":"exit-names","for":["reviewer"],"text":"The game map names one exit, Horutoto Ruins, with an arrow pointing down. Here the road past z4p0 runs down and then west to (704, 672), so its arrow starts there and points west, and the name is the zone's, Inner Horutoto Ruins. The two exits to Full Moon Fountain are not on the game map. They lie about 280 px apart, so each has its own name.","applies_to":{"box":[238,640,916,960]}},
{"id":"fountain-arrow","for":["reviewer"],"text":"The arrow of exit z4p6 points south from the open end of its short road, though that piece points west: the real way turns south under the way of z4p0, and an arrow to the west would run into that way.","applies_to":{"box":[736,660,784,752]}},
{"id":"one-way-size","for":["reviewer"],"text":"The red one-way arrow at the drop (779, 672) has the stencil's own size and is wider than the corridor, so its head lies over both walls and its tail ends beside the way of z4p0. The drop is judged from the shapes only.","applies_to":{"box":[735,651,847,691]}},
{"id":"stairs-short","for":["reviewer"],"text":"Many flights in the hall are only 5 to 7 px long and have two treads. The first and last treads of some longer flights are left out, so that compose does not fill the landing between two flights with treads. The steps down to the four low passages have no side walls, as the cartographer left out the low walls there.","applies_to":{"box":[726,985,827,1194]}}]
json.dump(H,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 169/1, round r0

No remarks and no findings to answer.

## Drawn
- Stairs: five flights down to the canal bed, the climbing corridors in the north, north of the hall and south-east of it, and the flights in the hall.
- One red one-way arrow at the drop by exit z4p6, from west to east.
- Three exit labels: Inner Horutoto Ruins, and Full Moon Fountain twice.

## Not drawn
- Water: the game map shows none and the canal bed is dry stone. The data flags three small spots under the bridges.
- Landmarks and place names: the game map has none.

## Unsure
- Whether the drop at z4p6 is really one way: judged from the shapes, not from the game.
- Whether the arrow of z4p6 should point south, where the way really goes, or west, as its drawn piece does.
- The red arrow is large for a corridor 12 px wide.
- Whether the editors want water in the canal because of the zone's name.
''')
