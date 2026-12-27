import json
p='out/handoff.json'; h={x['id']:x for x in json.load(open(p))}
C,R,D='cartographer','reviewer','decorator'
h['loops-not-in-data']['text']="The game's map draws three corridor loops and three long rooms that this map's own geometry lacks: its rooms there are 12.8 map units square and end at a wall, and the pictures and wall lines of this map end at the doors. The trim did not remove them. New in this run: another copy of the tower in the same zone has all of them, see loops-measured. The earlier note, that no geometry of them exists, held only for this place in the zone."
new=[
{"id":"loops-measured","for":[C,R],"applies_to":{"box":[209,209,303,303]},"text":
"Measured shapes for the three loops and long rooms, from the copy of the tower with its hub at (352, 128) in the whole zone (./mg extract view 9/8 --trim none --of zone --box 301 77 403 179). Its hub, halls and other rooms are the same as here, moved by (+96, -128), and moved back its loops lie on those of the game's map. Its floor is at height 0 too. In map units of this map, read from the picture to about 0.3, as x0-x1, y0-y1. "
"North-west: room 209.6-238.4, 241.6-254.4; loop outside 212.9-235.2, 212.8-241; block inside 219.2-228.8, from 219.2 south; doors in the room's north wall at x 214.8-217.2 and 230.8-233.2. "
"North-east: room 257.6-270.4, 209.6-238.4; loop outside 271-299.2, 212.8-235.2; block inside from the room to 292.8, 219.2-228.8; doors in the room's east wall at y 214.8-217.2 and 230.8-233.2. "
"South-east: room 273.6-302.4, 257.6-270.4; loop outside 276.8-299.2, 271-299.2; block inside 283.2-292.8, south to 292.8; doors in the room's south wall at x 278.8-281.2 and 294.8-297.2. "
"So the far leg of each loop also has a narrow doorway, about 10 px, like the near one. Feedback narrow-doorways says to leave the loops as they are because they have no measured geometry; the style guide wants a doorway at its true width. The feedback ranks first: whether the three far doorways change is for the editors, so name it in the report."},
{"id":"no-holes-or-pits","for":[C,D,R],"applies_to":{"box":[205,205,305,356]},"text":
"The ticket names holes and pits: this map has none in its data. The floor is closed, and everything but the staircase lies within 0.3 yalm of height 0. The small round bites in the corridor sides are pillars at the wall, not holes. All floor is laid stone and all walls are built."},
{"id":"stair-flights","for":[D,C],"applies_to":{"box":[220,304,241,356]},"text":
"The way south is a real staircase with steps, not a ramp. In map units: level floor to y 307, first flight y 307-332 (0 to about 7 yalms), landing y 332-336, second flight y 336-349, corner landing, then a last flight east x 228-239. Steps run across the whole width, x 221-227. The zone line at y 340 lies in the second flight."},
]
u=h['upper-pieces-are-no-floor']
u['text']="The data counts pieces over the floor as walkable (heights 3 to 22 yalms, listed under 'Not floor' in brief.md). They are no walkways or bridges: they are the back of the dome over the hub, wall cornices, pillar tops and ceiling edges. The cover's one patch no picture shows, at px (991, 1062), is the dome. The map has one storey. Draw no bars and no walls-hidden for them."
for n in new:h[n['id']]=n
json.dump(list(h.values()),open(p,'w'),indent=2,ensure_ascii=False)
