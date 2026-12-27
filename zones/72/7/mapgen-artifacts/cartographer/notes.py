import json
B=lambda *b:{"box":list(b)}
D=["decorator","reviewer"]
h=[
{"id":"hall-ledge","for":D,"meant":True,"applies_to":B(900,958,968,1090),"text":"The game map does not draw this line, the data has it: the west part of the hall lies 4.5 yalms below the east part and the round terrace. The data shows no stairs or ramp, so the low part has no way back and reach calls it an island. That is meant. A red arrow (E-09) may fit if it is a one-way drop; the data does not say how people get back up."},
{"id":"exit-doorway","for":D,"meant":True,"applies_to":B(1112,944,1128,976),"text":"The exit to Caedarva Mire is a true narrow doorway, about 6 px clear, like the three others in the corridor (R-06). The game map draws it as wide as the corridor. reach calls the exit not reachable because it expects a 40 px mouth; the doorway is open."},
{"id":"past-the-exit","for":D,"applies_to":B(1076,926,1120,976),"text":"Past the exit doorway the way runs on straight west and fades out, as on the game map. In the data it turns north at about u 1100 to a doorway at u 1088, v 928; that corner is left out on purpose."},
{"id":"hall-west-end","for":D,"applies_to":B(874,930,942,1118),"text":"The hall ends at the arcade, as on the game map. The gallery outside it, the rocks and the towers are only seen through the arches and are left out on purpose. The piers of the arcade are not drawn one by one."},
{"id":"stairs-corridor","for":["decorator"],"applies_to":B(1076,1012,1101,1036),"text":"A flight of steps climbs east here, from 0 to 4 yalms, about u 1077 to 1099. It is plain floor in the drawing."},
{"id":"hall-basins","for":["decorator"],"applies_to":B(944,1012,996,1078),"text":"Two basins with blue water: one on the round terrace at 955, 1024, one at 981, 1066. The floor runs on under them. The big round columns and the dark floor patterns in the hall are left out; the patterns are flat and no pits."},
{"id":"exit-label","for":["decorator"],"applies_to":B(730,940,1030,980),"text":"In my preview the exit label starts on the hall and its arrow lies along the hall's north wall. The game map has both north of the hall and the corridor, the arrow at about u 1030 to 1120, v 921."},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Alzadaal Undersea Ruins, map 72/7, round r0

There were no remarks and no findings.

## Drawn

- The arrival hall, with the arcade as one curve at its west end.
- A ledge inside the hall: the west part lies 4.5 yalms below the rest. The game map does not show it.
- The corridor, with its four narrow doorways at their true width. One of them is the door _205, one is the exit.
- The way past the exit to Caedarva Mire, straight west and fading out, as on the game map.

All walls are built and all floor is laid floor.

## Left out on purpose

- The gallery outside the arcade, the rocks and the towers: nobody gets there and the game map has none of it.
- The corner north behind the exit doorway.
- Columns, piers, basins, low kerbs and the cornices the brief lists as level 1. No floor-L1 is drawn.
- The trap doors _20r and _20s: they lie where this map has no floor.

## Reports that stay open

- `reach` names the exit and the low part of the hall. Both are explained in the handoff.
- `doors` finds no line at _205: its opening is there, about 7 px clear for a door of 6.4 px.
- `drops` still lists the pillars at the basin, the column bases and a pier of the arcade.

## Unsure of

- How people get from the low part of the hall back up. The data has no stairs and no ramp.
- Whether the ledge should be as strong as a wall, as the game map has no line there.
- Whether the editors want the exit as narrow as it is, or as wide as the corridor, as on the game map.
''')
