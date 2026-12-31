import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('tower-outline-open','no-labels')]
for e in h:
    if e['id']=='corridor-stairs': e['text']=e['text'].replace(', now drawn by the cartographer as',', drawn by the cartographer as')
h=[{"id":"tower-outline-closed","for":["reviewer"],"applies_to":{"feature":"tower-outline"},"text":"The large scalloped line is the outline of the whole tower, as the game map draws it. It is one closed line now, by the remark close-tower-outline; tower-outline-east is gone, as it is part of it. It stands 2 px north-west of the game map's line, so that its centre is that of the tower in the data (1024, 1024)."},
{"id":"exit-label-by-hand","for":["reviewer"],"applies_to":{"box":[1258,960,1540,1092]},"text":"The exit to Lower Delkfutt's Tower comes from the remark exit-lower-delkfutts. The data has no zone line for it, so exits.json does not list it. It is the only label: the game map prints no name but the title, and z4e5 and z4e6 lead inside this zone. svgq.py labels reports the grid line at y 1088 because it counts the empty space under the last line; the letters themselves end above it."}]+h
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 158/6, round r0

This run follows two new remarks. There are no open findings.

- **exit-lower-delkfutts, done**: the exit has its name, "Lower Delkfutt's Tower", in three lines, and a brown arrow that points east along y 1024, from x 1264 to 1316. There is no map number, door symbol or red arrow.
- **close-tower-outline, done**: the pale outline of the tower is one closed curve. Its east side is now the mirror image of its west side; the rest is unchanged.
- **Stairs**: unchanged, 11 lines in the corridor and 36 round the ring.
- **Water**: none on this map.

## Unsure

- The three lines of the name only just fit between the grid lines at y 960 and 1088. The label check still reports the lower one, because it counts the empty space under the last line. In the preview the letters are clear of it.
- The ring's step lines are 3.3 px apart at the shaft, closer than the 4 to 6 px of F-08. The last review accepted this (F006).
""")
