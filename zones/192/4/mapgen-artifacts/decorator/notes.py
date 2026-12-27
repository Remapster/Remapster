import json
json.dump([
{"id":"way-down-is-stairs","for":["reviewer","cartographer"],"text":"The way down to Toraimarai Canal is stairs, not ramps: 3D views and heights show steps of about 0.25 yalm in all its sloping parts. Treads are drawn 5 px apart, fewer than the real ones (F-08). The parts between are level and stay plain. The gap at the landing (y 634 to 656) is wider than the true landing (about 637 to 646): with a smaller one compose adds a tread on the level part. The last flight has only its first three treads, as the way fades out there.","applies_to":{"box":[984,600,1092,784]}},
{"id":"exit-label-at-way-end","for":["reviewer"],"text":"The arrow and name of exit z5cc start at the open end of the drawn way at (1088, 608), pointing east, not at the zone line at (1056, 688), because the drawn floor goes on past the line and turns there (E-05).","applies_to":{"box":[1050,580,1480,640]}},
{"id":"rose-tower-name","for":["reviewer"],"text":"The game map prints Rose Tower under its title, not at the tower. It is placed beside the tower as a place name, as the hall is too narrow for it. If the title of the finished map carries this name already, the label can go.","applies_to":{"box":[1130,876,1298,922]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 192/4, r0

No remarks and no findings to answer.

- Water, gold buildings, woods: the game map and the data have none, so none are drawn.
- Stairs: the steps up to the teleporter platform, and the flights of the way down to Toraimarai Canal. The 3D views show real steps there.
- Labels: Toraimarai Canal, with its arrow at the end of the drawn way; Rose Tower, beside the tower.
- Left out: the plinths of the pillars, the lamps and the wall mouldings. They are too small to help the player.

## Unsure

- Rose Tower is the second line of the game map's title. As a label it may repeat the title of the finished map.
- The landing near (1056, 642) looks longer than it is: treads next to it are left out, because compose joins two flights this close with a tread on the level part.
- The last flight, east of (1062, 608), shows three treads only, because the walls fade out there and the treads do not.
""")
