import json
H=[
{"id":"pit-north-end","for":["decorator","reviewer","editor"],"text":"The dark place at the north end is drawn as a pit (W-12, data-pit): about 6 yalm down, dark at the bottom, and stops.geojson has an unseen wall along its rim that stops people both ways. So no red arrow. In doubt: walkable.geojson and reachable.geojson both count its bottom as floor. If people can jump in during the game, it becomes a hole (data-hole) instead.","applies_to":{"box":[1012,536,1128,640]}},
{"id":"shelves-beside-pit","for":["reviewer"],"text":"The ice shelves west and east of the pit, 119 to 121 yalm, lie behind the wall and the unseen wall. They are left as bare paper on purpose, and wall-tfed2e on the east one is left out.","applies_to":{"box":[1012,536,1128,640]}},
{"id":"tunnel-past-exit","for":["decorator","reviewer","editor"],"text":"The map ends at the exit z06a, x 805. Only about 64 px past it are drawn, in context. The data has about 360 px more of tunnel, west and then south to a cut end at (628,1628), with no exit or passage there. It is left out on purpose, as the zone line fills the tunnel from side to side; svgq drops and diff --traced name lines there.","applies_to":{"box":[568,1360,805,1632]}},
{"id":"rock-shelves-paper","for":["reviewer"],"text":"Rock shelves 2 yalm and more over the floor have the wall line along their foot and bare paper behind, though the floor data counts their tops. The same holds for the inner side of the bends at (965,1360), (1385,945) and (1520,665). The low mounds on the outer side of the bends, about 1 to 1.5 yalm with gentle ends, are plain floor without a line.","applies_to":{"box":[935,540,1668,1475]}},
{"id":"passage-east","for":["decorator","reviewer"],"text":"The way to map 6/0 (Southeast Entrance) is open at x 1668. The traced line across it at x 1689 is only the edge of the data and is left out.","applies_to":{"box":[1640,530,1740,645]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: Bearclaw Pinnacle, map 6/105, round r0

There were no remarks and no findings, and there is no game map to compare with. Shapes come from the texture map, the height map and the traced lines.

## What I drew
- One ice tunnel as natural ground, with natural walls. The traced lines had the class for built walls; I changed it.
- The gaps in the traced lines at the bends are closed, along the foot of the rock.
- The pit at the north end, closed and marked as a pit.
- The exit to Uleguerand Range and the passage to map 6/0, both open, each with 64 px of floor past it.
- The main floor's height is set to 118.5 yalm, the level of the crossing.

## Moved or left out on purpose
- The tunnel past the exit to Uleguerand Range, about 360 px in the data. The zone line fills the way there.
- Tops of rock shelves that people cannot walk up, and the ice shelves beside the pit: bare paper.
- The traced line across the passage in the east, which is only the edge of the data.

## Checks
- Loose ends, reach and doors: nothing found.
- Drops: three with no line, all in the tunnel past the exit. Three more are the backs of shelves whose foot has the wall.

## Unsure of
- Pit or hole: an unseen wall runs along the rim, but the floor data counts the bottom as reached. Nobody has tried it in the game.
- Whether people ever walk the tunnel past the exit.
''')
