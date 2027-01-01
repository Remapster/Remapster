import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id'] not in('no-names','jade-sepulcher')]
h[:0]=[{"id":"no-names","for":["reviewer"],"applies_to":{"box":[596,768,1452,1200]},"text":"The only label is the exit Jade Sepulcher, from remark jade-sepulcher. The game map prints only its title, and the brief lists only passages, which get no name (E-04)."},
{"id":"jade-sepulcher","for":["reviewer"],"meant":True,"applies_to":{"box":[420,840,720,980]},"text":"The exit follows remark jade-sepulcher: type exit, brown exit arrow up from the end of the alcove, name on the paper north-west of it. The wall at the end of the alcove stays closed, though E-01 opens the wall at an exit, because the remark keeps the walls as they are. The arrow therefore starts just outside that wall. The remark asks for the exit arrow, so there is no red one-way arrow, though no way comes back through the door. The label has no link field: the exit is in neither exits.json nor the brief, so no file here gives its zone number."}]
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Mamook, map 65/3, round r0

A run for a regeneration ticket, with one new remark. No open findings. decor.svg is unchanged.

- jade-sepulcher, done: the northern alcove of the west cave has the exit name Jade Sepulcher and an exit arrow pointing up. The name stands on the paper north-west of the alcove, as the chamber and tunnels to the north-east leave no room to centre it. Walls, dais and steps are as they were.
- arrow-starts-above, done in the last run and kept: the arrow at K-9 points south-west, square across the ledge.
- arrow-to-map-1, done in the last run and kept: a small arrow points up where the two north-west tunnels meet.

## Unsure
- The wall at the end of the alcove is closed, as the remark keeps the walls. The guide (E-01) would open it at an exit.
- The door works one way only. The remark asks for the exit arrow, so there is no red arrow.
- The new label has no link to its zone: no file here gives the zone number.
- At K-9 only about 2 px stay free at each end of the arrow. The remark keeps its size.
- The drops at K-9 and at the north-west tunnels are measured from the heights, not tried in the game on this map.
- In 3D the stream beds look like mud, and the game map shows no water. They are drawn to match 65/1.
''')
