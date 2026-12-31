import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='door-side']
d={e['id']:e for e in h}
w=d['west-barricade']; assert '(brief, row 5)' in w['text']; w['text']=w['text'].replace('(brief, row 5)','(brief, row 6)')
d['south-door']['text']="Exit L-8 is gone. The tunnel runs on north through the open door _2k6 into Qulun Dome, on this map (remark draw-the-dome). It is no passage: no faded end, no exit name, no arrow. The game map has a burnt hole here, so the shape comes from the data. The neck at y 960 is the door, 8 px wide."
d['east-chamber']['text']="Exit M-8 is gone. The tunnel runs on west through door _2k4 into a chamber, and north from it through the open door _2k5 into Qulun Dome, on this map (remark draw-the-dome). No passage, faded end, exit name or arrow. The chamber is new against the original and lies under the burnt hole of the game map. It is walked through, so it is floor with walls and no room. The small necks are the doors, 8 px wide."
d['small-changes']['text']="Table rows 2 and 4 (gone ground, G-7 and F-7) and rows 3 and 5 (new lamps and a small ornament, M-6 and G-7) change nothing in the drawing: mg view shows level chamber floor with crates, jars, lamps and wooden frames at rows 2, 4 and 5. Row 3 goes by the names in the table only."
box=lambda *b:{"box":list(b)}
h+=[
{"id":"dome","for":["decorator","reviewer"],"applies_to":box(1497,862,1575,960),"text":"Qulun Dome (remark draw-the-dome, table row 1) is a rock hall, drawn as floor with natural walls in the group qulun-dome. It is no room: people walk through it from door to door. It still needs its name. The original and the game map have nothing here, so there is nothing to compare it with but the data."},
{"id":"dome-shelf","for":["decorator","reviewer"],"applies_to":box(1502,862,1570,918),"text":"The wall stands at the back of the rock shelf that runs round the north, west and east sides, not at the edge of the walkable floor. The shelf is 1 to 2 yalm high, up to about 10 px wide and nobody gets onto it: by W-05 it has no line of its own, and the brief lists it as floor nobody walks."},
{"id":"dome-things-left-out","for":["decorator","reviewer"],"applies_to":box(1516,866,1556,920),"text":"Left out on purpose. Two low plank fences, about 9 yalm long, run south from the pillars at (1521,883) and (1551,883): they are the brief's two barriers, and people walk round them (W-08, small free-standing fences). Three pillars, at those two spots and at (1536,917), each leave a hole under 9 square yalm (W-08). The stone platform of two steps at the north wall, (1536,870), about 2 yalm high under a banner with a red sign, stands against the shelf and has no wall line. If the dome looks empty, the platform and the pillars are what a player finds the way by; that is for the decorator to decide."},
]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Cartographer, 92/15 Beadeaux [S], round r0

**draw-the-dome: done.** Qulun Dome at L-7 is drawn with its walls, in a group of its own. The tunnels at L-8 and M-8 run through the open doors _2k6 and _2k5 into it, and the two faded ends there are gone. Nothing else in the drawing changed.

- **Shape**: a rock hall with natural walls. The traced lines had gaps, so the north side and the west side are closed along the edge of the rock in the texture and height maps.
- **The shelf**: a rock shelf, 1 to 2 yalm high and up to about 10 px wide, runs round the north, west and east sides. The wall stands behind it and the shelf has no line of its own (W-05). The hall is therefore a little wider than the walkable floor.
- **Left out**: two short plank fences, three pillars and the stone platform at the north wall. They are in the handoff for the decorator.
- **No room outline**: people walk through the dome from door to door, so it is floor with walls.

**Not carried over from the original** (`floor-7`, `floor-9`): both are the ways past exits that are gone here, so they stay out.

**From the last run, unchanged**: the west tunnel ends with a wall at the gate at x 1088 (F001, refusal accepted). The handoff has the new row numbers of the brief's table.

Checks: `lint`, `reach` and `doors` are clean. `drops` lists nine short ones beside walked floor, up to 1.5 yalm. Three are in the dome: the foot of a pillar and the two steps of the platform. The other six are at the steam vents and statues and in the large chamber in K-7, in parts taken over from the original, and stay as approved.

Unsure of:

- Whether the two fences in the dome should be drawn. They are about 14 px long each, and people cannot walk through them.
- Whether people reach the west tunnels in the game. The brief counts their floor as out of reach, but the game map draws them and the brief lists two passages there.
- Whether the gate at x 1088 ever opens in the game. The data lists no door there, but it has a keyhole.
''')
