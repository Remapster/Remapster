import json
h=[
{"id":"new-stairs","for":["reviewer"],"text":"Six flights drawn in the three new corridors (places 1 to 3 of the brief's table), five lines each, 5 px apart as on the west stairs. The height map shows even treads there, in the same pattern as on the approved west stairs. The game map shows none of these corridors.","applies_to":{"box":[1086,794,1126,832]}},
{"id":"cages-hang","for":["reviewer"],"text":"zva_cage01 (place 4 of the brief's table): the cages in the north-east hall hang from the ceiling and people walk under them, so nothing is drawn.","applies_to":{"box":[1076,884,1100,908]}},
{"id":"new-rooms-empty","for":["reviewer"],"text":"The three new rooms are left plain: a low rim, under 1 yalm, round a slightly sunken floor, and small things along the walls. No file here gives them a name, so they have none. The map has no labels, as the original."}
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, decorator, 155/3 Castle Zvahl Keep [S], r0

There were no remarks and no findings.

- Added: the stairs in the three new corridors (north, east, south), two flights each, five lines a flight.
- Left as on the original: the five circles in the main hall and the west stairs.
- Not drawn: the cages in the north-east hall, which hang from the ceiling, and the small things along the walls of the three new rooms.
- No labels: the game map prints no names here, and the map has no exits to other zones.

Unsure of: whether the three new rooms should show their slightly sunken middle. I left them plain, as the step is under 1 yalm.
""")
