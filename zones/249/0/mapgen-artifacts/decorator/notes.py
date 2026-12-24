import json
h=[
{"id":"hilltops-no-outline","for":["reviewer"],"text":"The game map draws outlines of the rock heights round the town. They are left out in the decor too: the brief lists the hilltops under Not floor and asks for no outline.","applies_to":{"box":[740,800,1280,1260]}},
{"id":"exit-label-west","for":["reviewer"],"text":"The label Buburimu Peninsula and its arrow stand at the west end of the drawn road, after E-05. The game map prints the name east of the road, with the arrow on the road.","applies_to":{"box":[450,640,1050,900]}},
{"id":"blacksmiths-leader","for":["reviewer"],"text":"The leader of Blacksmiths' Guild Salesroom crosses the outline of room 489 and one street wall. The room lies under the upper terrace, so the leader has to cross the terrace's edge as well; the game map's leader takes the same way.","applies_to":{"box":[755,1160,860,1290]}},
{"id":"sailors-stay-one-leader","for":["reviewer"],"text":"The game map gives Sailors' Stay two leaders, one to each storey. The label format holds one; it ends in the upper storey. Both storeys are one outline.","applies_to":{"box":[1052,976,1108,1100]}},
{"id":"boat-moved","for":["reviewer"],"text":"The boat in the dock is drawn about 1 px east of its place and slightly narrower, so that its outline keeps off the coast.","applies_to":{"box":[974,1160,998,1210]}},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Mhaura, 249/0, round r0

No feedback and no findings to answer.

## Drawn
- Water: the harbour, one wash inside the coast, also under the jetty and pier.
- Landmarks: the Sea Travel Agency in gold, the boat in the dock, the Main Gate as a short line on each side of the road.
- Stairs: the eight flights the cartographer named, checked in the texture and height maps.
- Decorations: three rowing boats and two stacks of crates where nobody walks, and the inn's counter. The game map does not draw these.
- Labels: the eight names the game map prints, and the exit.

## Unsure
- The outlines of the rock heights, which the game map draws, are left out as the brief asks.
- The exit's label stands at the west end of the road (E-05), not east of the road as on the game map.
- The leader of the Blacksmiths' Guild Salesroom crosses its room and one street wall; I found no way with fewer lines.
- Sailors' Stay has one leader; the game map has two.
""")
