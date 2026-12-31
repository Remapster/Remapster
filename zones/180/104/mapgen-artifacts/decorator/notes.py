import json
json.dump([
{"id":"platform-line","for":["reviewer"],"text":"The arena's platform is 0.4 yalm high and people step onto it from every side, so its outline is the lighter rm-s-detail, not rm-s-building (L-01): the heavy line read as a second wall close to the pillars. It has no paper fill because it is walked on. Its north-east side is drawn about 2 px inside the true edge, to keep clear of the pillar's wall.","applies_to":{"box":[468,812,714,1018]}},
{"id":"step-lines","for":["reviewer"],"text":"The platform has two broad treads and each corridor flight three edges about 19 px apart. They are drawn as lines 5 to 6 px apart, as F-08 asks, so there are more lines than steps.","applies_to":{"box":[1205,1085,1362,1208]}},
{"id":"exit-at-door","for":["reviewer"],"text":"The arrow of the exit z506 starts where the drawn way ends, past the door, not at the zone line 10 yalms before it. The name is wrapped because on one line beside the arrow it would leave the frame.","applies_to":{"box":[1690,1240,1940,1344]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, La'Loff Amphitheater (180/104), r0

There were no remarks and no findings, and there is no game map: everything drawn comes from the texture map, the height map and the 3D view.

- **Arena:** the low platform with its 12 sides, the ring in its paving, and the steps between two rails on its east side.
- **Corridor:** the two flights of steps, from wall to wall.
- **Exit:** the name and arrow of Ru'Aun Gardens are moved clear of the east door. The arrow starts where the drawn way ends. The name is on two lines so that it stays inside the frame.
- **Left out:** water, trees and arrows for drops, as the data has none; names for the arena or its parts, as no file here gives one; the small six-sided paving marks, as too fine.

## Unsure

- The platform has the lighter line, not the landmark outline of L-01, because people step onto it from every side. The heavy line looked like a wall.
- The ring is only a pattern in the paving. It can go if the platform should be plainer.
- The door in the east is shut in the 3D shapes. That it is the way out follows from the exit in front of it.
- The zone may have other arenas of the same shape (T-07). I see only this map and could not compare.
""")
