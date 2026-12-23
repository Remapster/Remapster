import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The plan follows the floor data and the game's map throughout: all corridors, rooms, the ring and its two open drops are there, walls join, and every way is open. No fault would mislead a player. Three blemishes are left: the stone door's stubs sit half under a grid line, the climbing corridors have no height tone, and one rough wall end juts past its corner."
d['coverage']['H-6']+="; the climb shows no tone (see the finding)"
d['coverage']['G-8']+="; a small spur at the west hall's mouth"
d['coverage']['H-10']="south hall, its cut corner and passage mouth match; the two stubs at the stone door _47n leave the way open but lie half under the grid line"
d['new']=[
{"agent":"cartographer","cell":"H-10/d2","box":[1080,1232,1094,1264],"ids":["wall-tea386","wall-1"],"severity":"low","category":"readability",
 "title":"The stone door's two stubs lie half under the grid line",
 "text":"wall-tea386 and wall-1 stand at x 1087, and the grid line at x 1088 (2 px wide) is drawn over their east half. At normal size they look like a thicker bit of grid, and the closed end with the braziers reads as one hall with the rest. Right: both stubs clear of the grid line, for example at x 1085, still joined to the hall's walls at y 1235 and y 1261, with the opening between them as it is. That is about 1 yalm off the door's true place (1086.7), too little to mislead. Also in: I-10."},
{"agent":"cartographer","cell":"H-6/c1","box":[986,730,1126,915],"ids":["floor-1"],"severity":"low","category":"readability",
 "title":"The long climb in the north corridor has no height tone",
 "text":"The height map gives 15.6 yalm at (1120, 900), 32.7 at (1120, 760) and 55.1 at (992, 760), but map.svg gives all of floor-1 one plain tone (only tone.L0.b0, white), so nothing shows that this way climbs about 40 yalm. The same holds for the west corridor, 28.4 at (800, 1120) and 31.8 at (830, 1120), and the east one, down to 8.2 at (1284, 992). Right: the high end a little lighter and the low end a little darker than the halls, which stay plain. Try closer heights with mg tone, such as lowest 8, main 15.7, highest 55. If the floor still comes out in one tone, compose takes the whole floor as one area: say so in the reply, and it goes to compose. The game's map shows no tone here, so this is only a help. Also in: I-6, I-7, F-9, J-8."},
{"agent":"compose","cell":"G-8/c3","box":[898,1036,912,1050],"ids":["wall-tda7f2"],"severity":"low","category":"design",
 "title":"The rough wall's end juts past the corner at the west hall",
 "text":"In map.svg the wobbled outline of wall-tda7f2 ends in a small point about 1.5 px east of the corner at (904, 1043), where it meets the straight wall-t15c1d. drawing.svg has both lines ending on the same point, so the point comes from the wobble's cut end. Right: the rough line's end stays within the corner of the straight wall."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 151/2

All 16 cells looked at. Nothing found that sends the map back; three low findings.

What the reports list and why it is fine:
- lint: the two free ends of ledge-t4d7e6 flank the ramp to the idol's platform, which stands 1.9 yalm over the room.
- reach: one island, because the map has no zone lines. All floor is connected.
- doors: _47l, _47m and _47n have no line across the way, so they are open.
- drops: four pillar feet, left out as on the game's map. The other twelve have a drawn line just off them.

Unsure of:
- Height tone: whether other tone heights are enough, or compose treats the connected floor as one area. Not tried here.
- North corridor: the game's map closes it at about (992, 780). This map leaves it open where its floor data ends. I took the surveyor's word that it goes on in another map of the zone.
- The two openings in the ring: whether players can jump down is not in the data, so no one-way mark is asked for.
""")
