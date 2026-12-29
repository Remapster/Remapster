import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='hills-moved':
        e['text']+=" The two hills at (1174, 1042) and (1194, 1063) stand a little below their printed place, clear of the ledge at the south end of the east basin."
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 79/4, round r0

No remarks and no findings were open. The decor of the last run was the start; the whole map was compared with the game map again.

**Changed:** the floor south of the east basin's ledge is gone (remark east-basin-south-ledge), so the two hills of the game map there have room again. hill-13 moved from (1212, 1022) to (1174, 1042) and hill-14 from (1186, 1060) to (1194, 1063), one behind the other as on the game map. Nothing else changed.

**On the map:** the sea round Hediva Isle and Azouph Isle with the bay and two small inlets in the west; the pond in the hollow with its edge; 23 hills. The game map shows no trees, stairs or buildings, so there are none. Labels: Hediva Isle, Azouph Isle, and the exit Alzadaal Undersea Ruins.

**Not at the game map's place**
- Hills that would stand on the floor of the north or east basin, or on the hollow's line, stand beside it.
- Hediva Isle is printed half over the coast; here it stands wholly beside the isle, on the sea.
- The exit's arrow starts at the south end of the way past the exit; its name is in the sea south of the isle. `svgq.py labels` reports it as over water: this is meant.

**Unsure**
- Whether the two small inlets at the west edge are water: the game map is faint there. The short coast line at (64, 599) to (86, 606) is a guess.
- The water of the bay and the middle inlet runs through the frame to the map's edge at full colour, where the open sea fades. compose does that.
- The inner ledges (1.1 to 2.5 yalm) have no one-way arrows: no data here says that people drop down them.
''')
