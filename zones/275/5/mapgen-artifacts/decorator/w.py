import json
h=[
{"id":"little-decor","for":["reviewer"],"text":"decor.svg has no shapes and labels.json has no labels, on purpose. The game map prints no name and draws no landmark or water here, the brief lists no exit to another zone, and there is no feedback for the decorator. The paving patterns in the halls are flat floor and were left out. The views in 3D of the halls and the east corridor show no root, so the stencil great-root is not used.","applies_to":{"box":[768,651,1223,1255]}},
{"id":"no-ledge-arrows","for":["reviewer"],"text":"The two arrows that F004 of the last run asked for, oneway-east-ledge and oneway-west-ledge, are taken out. E-09 now names this hall: a ledge has no arrow where a ramp in the same hall leads back up (Akaden and Spalose, 2026-12-30). The ledge lines stay.","applies_to":{"box":[1014,850,1090,893]}},
{"id":"no-stairs","for":["reviewer"],"text":"No stairs: the corridors and the ramp of the large hall climb smoothly in the height map, and their texture is paving without treads. The dark striped bands across the north of the large hall are short slopes, about 1.4 yalms at most over some 6 px by the last run's samples, so they stay plain floor (F-08).","applies_to":{"box":[1014,804,1090,890]}},
{"id":"shaft-corridor-tone","for":["reviewer"],"text":"In the preview the floor of the corridor to the lift shaft turns darker at one straight edge across it, at about x 1013, from there to the shaft. The height map shows a slope there from 150 down to 140 yalms and no step. Nothing in decor.svg or drawing.svg draws this edge, so it seems to come from the ground tone that compose lays on. It can be taken for a step.","applies_to":{"box":[983,1171,1073,1189]}},
]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 275/5, round r0 (regeneration ticket)

- The two red one-way arrows at the ledges of the large hall are taken out. The style guide (E-09) now names this hall: no arrow where a ramp in the same hall leads back up. This takes the place of F004 of the last run.
- The new floorplan (piers in the west hall, lift shaft as a brown pit) needs no decor. The shaft has no lift, name or arrow, as the remark lift-shaft-pit asks.
- Otherwise nothing is added: the game map shows no names, landmarks or water, and the brief lists no exits to other zones. The slopes are ramps, so there are no stairs. decor.svg and labels.json are empty on purpose.
- The preview was compared with the game map over the whole drawn area.

## Unsure

- In the preview the corridor to the lift shaft turns darker at a straight edge at about x 1013, where the floor only slopes. It seems to come from compose, not from the drawing or the decor.
- The striped bands north of the ramp look a little like steps from above; the height map shows short slopes.
""")
