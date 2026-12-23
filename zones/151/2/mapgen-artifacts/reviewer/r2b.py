import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-10":"both stubs of the stone door stand clear of the grid line, join the hall's walls and leave the way open","I-10":"closed end now reads as a room of its own behind the stubs; braziers in place"})
c=[x for x in d['changes'] if x['id']!='F004' and x['id']!='F002']
c+=[{"id":"F002","status":"fixed","why":"wall-tea386 and wall-1 stand at x 1085, clear of the grid line, joined at y 1235 and y 1261, with the same opening"},
{"id":"F004","status":"open","why":"the point at (904, 1043) is still there in map.svg; it is compose's to fix, and only a blemish"}]
d['changes']=c
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 2, map 151/2

All 16 cells looked at again. The north corridor is closed at its wall and the stone door's stubs are clear of the grid line. Only two low findings are left, both for compose: no height tone on the climbs (taken over from F003), and the rough wall's end at the west hall (F004).

What the reports list and why it is fine:
- lint: the two free ends of ledge-t4d7e6 flank the ramp to the idol's platform, which stands 1.9 yalm over the room.
- reach: one island, because the map has no zone lines. All floor is connected.
- doors: _47l, _47m and _47n have no line across the way, so they are open.
- drops: four pillar feet, left out as on the game's map. The other twelve have a drawn line just off them.
- The surveyor's open-ends handoff still counts the north corridor among the open ends. That is out of date; the drawing is right.

Unsure of:
- Whether players can jump down through the two openings in the ring, or drop into the north corridor from the passage above its end wall. The data does not show it, so no one-way mark is asked for.
""")
