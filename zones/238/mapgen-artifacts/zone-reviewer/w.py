import json
new=[
{"map":"238/2","role":"decorator","cell":"H-5","box":[1046,570,1104,700],"ids":["north-way"],"severity":"medium","category":"missing",
"title":"The passage north has no arrow",
"text":"The way north from the walkways is the passage to map 238/1. It fades out at about (1074, 690) with nothing to say that it leads on. The game map prints an arrow there, pointing north, from about (1080, 638) to (1080, 554). On 238/1 the other side of this passage has its arrow (south.arrow and south.arrow-head in decor.svg), so the two sides do not match, and on this map the way reads as a dead end. Right: one arrow in the group north-way, drawn as on 238/1 (rm-s-leader for the shaft, rm-f-label for the head, about 82 px long), pointing north from just past the end of the drawn way, for example from (1074, 672) to a tip at (1074, 590). No name and no map number beside it (E-04)."},
{"map":"238/1","role":"decorator","cell":"E-8","box":[536,1036,1062,1360],"ids":["guild.west","guild.east","tavern","hostelry","catalyst-shop"],"severity":"low","category":"design",
"title":"The round huts have corners here and are round on 238/2",
"text":"The huts on the lake are one kind of building on both maps, with round ends in the texture and on the game map. On 238/2 hut.west, hut.middle and hut.east have smooth round ends; here these five are polygons with visible corners, so the maps do not look drawn by one hand. Right: the same places, sizes and angles, with round ends as on 238/2. The landings, the labels and the dots of the leaders stay where they are. Also in: F-9, F-10, H-9."},
{"map":"238/2","role":"decorator","cell":"J-8","box":[1218,970,1343,1156],"ids":["rhinostery.building"],"severity":"low","category":"design",
"title":"The Rhinostery has round ends, its sister buildings on 238/1 cut corners",
"text":"The Rhinostery is the same kind of building as the Optistery and the Aurastery on 238/1: two halls joined by a corridor. The game map draws all three with cut corners. 238/1 follows it; here both halls end in smooth half circles. Right: cut corners at the ends of both halls, as optistery and aurastery.building have them on 238/1, with the place, the size, the corridor and the stairs' edge as they are."},
]
json.dump({"format":"remapster-review-delta/1","summary":"The two maps fit together: the passage between them is open on both and lines up, and names, floor tones and water colour agree. The passage's arrow is missing on 238/2, and the gold buildings of one kind are drawn in two ways.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 238 (Windurst Waters)

Three findings: one medium (238/2 has no arrow at the passage north), two low (round ends and cut corners of the gold buildings).

## For the editors: the Blacktea River lies in two places

Where both maps show the river, its courses differ by up to about 90 px. At the height of y = 1514 on 238/1 (y = 682 on 238/2), the west bank is at about x = 1265 on 238/1; the bank of 238/2 would lie at about x = 1197 there.

- 238/2 follows its game map, and the game map of 238/1 has the same bend to the west.
- 238/1 goes its own way south of about y = 1400, to the east. The game's data does not settle it: its water ends at about y = 1392, and south of that is grass.

By the maps alone, 238/1 is the one to change. I raised no finding, because the remark `pond-green-water` says that shapes and edges stay as they are, and `labels-as-before` puts the river's name on the river as it is drawn now. Moving the river means moving that name. Nobody walks there, so no player goes wrong. Should the river on 238/1 follow the game map?

## Unsure

- The round ends: the game map draws the huts round and the three large buildings with cut corners. The texture shows all of them round. I went by the game map; if the editors want one form for all, the low finding on the Rhinostery falls away and the Optistery and the Aurastery change instead.
- The river's name lies on the water on 238/1 (an editor's position) and beside it on 238/2 (where the game map prints it). I left both.
- `passages.json` lists four places where the floor meets, all on hills outside the walls. The real passage, at about (832, 1568) on 238/1 and (1088, 736) on 238/2, is not in it. I checked it by eye and by position: both sides line up within a few px.
""")
