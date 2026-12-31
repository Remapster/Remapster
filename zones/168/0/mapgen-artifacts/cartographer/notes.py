import json
h=[
{"id":"hole-rim-climb","for":["decorator","reviewer","editor"],"text":"The tunnel comes up through a hole in the corridor's floor. Its east rim (ledge-1) is a sharp ledge of about 2.5 to 3 yalm, with no ramp in the pictures. It is the only way from the exit to the hall, so people must get up it somehow; the data knows only the way down. I drew the ledge right across. Proposal for the decorator: the red two-way arrow of a climb (E-09) at about (972, 1086), small. Question for the editor: do players climb up here, or are they carried up? Then the arrow or a jump line follows from the answer.","applies_to":{"box":[936,1064,980,1104]}},
{"id":"hall-behind-rim","for":["reviewer"],"meant":True,"text":"reach reports the hall and the corridor as an island, because the ledge at the hole lies between them and the exit. The ledge is a real drop; see hole-rim-climb.","applies_to":{"box":[918,405,1220,1100]}},
{"id":"corridor-west-unreached","for":["decorator","reviewer"],"meant":True,"text":"Nobody reaches the corridor west of the hole: its rim is about 3 yalm over the tunnel and earth fills it to the roof at x 904 (wall-1). Drawn with pale lines (F-03). Its far end at y 1196 has neither exit nor passage, so a pale wall closes it (E-01).","applies_to":{"box":[828,1068,948,1200]}},
{"id":"bench-and-niches","for":["decorator","reviewer"],"text":"The bench with the eight slabs and the niches behind it are out of reach. The bench is about 1 yalm over the top kerb. They are laid floor of the hall, so they stay floor, not bare paper (F-02, F-03); the walls and the rear edge there are pale, the front edge has full strength. The low steps below the bench have no line.","applies_to":{"box":[966,404,1170,530]}},
{"id":"altar-needs-landmark","for":["decorator","reviewer"],"text":"The floor runs on under the plinth and the tablet, and the four bench edges stop at its sides, x 1045 and x 1091. They look loose until the altar is drawn there: plinth about (1045, 425) to (1091, 503), tablet about (1050, 430) to (1086, 472). The slabs stand between the front and rear bench edges.","applies_to":{"box":[1040,420,1096,508]}},
{"id":"stage-ramp","for":["decorator","reviewer"],"text":"The stage is about 2.3 yalm high. The way up is a plain ramp without steps, x 1051 to 1085, y 573 to 602: no stairs to draw, and no drop arrow (E-09), as the ramp is in the same hall. The kerb steps round the bench, along (1012, 522) to (1041, 478) and its mirror image, are too low for a wall line. The brief has the front of the stage as level 1; I drew the hall as one floor-L0 piece, as the floor under the stage is buried and no floor.","applies_to":{"box":[964,474,1172,604]}},
{"id":"way-past-exit","for":["decorator","reviewer"],"text":"The exit to Quicksand Caves lies across the tunnel at y 1308. Past it I drew only a short way, to about y 1365. The data's tunnel goes on to (1180, 1644), but people have left the zone by then (E-02).","applies_to":{"box":[920,1300,1220,1650]}},
{"id":"tunnel-rocks","for":["decorator","reviewer"],"text":"The bulges in the tunnel's sides at (946, 1137), (968, 1180) and (962, 1300) are rocks that lean on the wall; the outline goes round them and the small pockets behind them.","applies_to":{"box":[916,1104,1016,1330]}},
{"id":"map-name","for":["reviewer","editor"],"text":"The round's message calls 168/0 Chamber of Oracles. The compose command, given zone 168 alone, lists three maps: 168/0 (East Entrance), 168/101 (Arena) and 168/102 (West Entrance). But this folder's data for 168/0 has tunnel, corridor and hall together. Please check the map's name and that its cut is the one wanted."}
]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write('''# Chamber of Oracles, 168/0, round r0

First drawing. No feedback and no findings to answer. There is no game map, so the shapes come from the traced lines, the height map, the texture map and the 3D views.

## Drawn
- The hall: the wall and its pillars against it, made simpler and the same on both sides; six free pillars as closed rings; the stage's edge, open at the ramp; the bench with the slabs.
- The corridor, with an opening as wide as the door into the hall.
- The tunnel by hand, as none of its sides was traced. The outline goes round the rocks that lean on them.
- The hole where the tunnel breaks into the corridor, with a ledge on its east and west side.
- The corridor west of the hole in pale lines, as nobody gets there.

## Left out or moved on purpose
- The traced line across the hall at y 524: a buried floor ends there, and no wall stands.
- The traced lines of the altar: a landmark for the decorator.
- The bench's front line is moved up to 19 px, to the foot of the slabs, where the height map has the step.
- The shallow pilasters of the corridor and the low kerbs of the hall.
- The tunnel beyond the exit, but for a short way.

## Not sure
- How people get up the ledge at the hole, 2.5 to 3 yalm. It is the only way to the hall, and the data shows only the way down.
- Whether the far end of the west corridor should be closed. The data just stops there; I closed it by E-01.
- Whether the bench and the niches, out of reach, should stay floor.
- The map's name and cut: the tool lists 168/0 as East Entrance, beside an Arena and a West Entrance, and the message calls it Chamber of Oracles.
''')
