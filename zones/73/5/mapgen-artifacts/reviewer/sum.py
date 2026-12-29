import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map shows every hall, corridor, doorway and both flights of stairs of the game map in their true place, with simple straight walls that join. No fault found. It has no exits, names or water, as the data and the game map have none."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, 73/5 Zhayolm Remnants

No findings. All 15 cells looked at; shapes, doorways and stairs agree with the texture, the heights and the game map.

What the checks flag, and why it is fine:

- reach: the one "island" is the whole map. The data has no exit or passage.
- doors: _21d and _21e are open; the wall line stands 3 px beside the door.
- drops: 64 spots of at most 1.6 yalms. The tallest 18 were read, all small pieces along the walls and at the column bases; W-05 and W-08 give those no line.

Unsure of:

- The sunken hall (-4) and the raised hall (+4) have the same tone as the rest. One step of tone is 15 yalms, and H-01 says a map with little height hardly changes colour, so this is no finding. An editor who wants them to differ would have to change that.
- The central hall is closed north and south, although the walkable data runs through. In 3D both walls are brick with a column before the middle, and the game map draws two walls.
- The four blind doors are drawn as plain wall, as on the game map. They were not looked at in 3D.
- The three teleporters have no sign. The game map has none, and signs for warps are not built yet (P-01).
""")
