import json
st=[(832,896,'east'),(832,1024,'west'),(1088,896,'east'),(832,1280,'west'),(1088,1152,'east'),(1088,1280,'west'),
(768,960,'north'),(1024,960,'north'),(1152,960,'south'),(768,1216,'north'),(896,1216,'south'),(1152,1216,'south'),(960,1216,'north'),(960,1280,'north')]
t='; '.join(f'({x}, {y}) up to the {d}' for x,y,d in st)
allb=[736,864,1184,1378]
json.dump([
{"id":"no-exits","for":["decorator","reviewer"],"meant":True,"text":"The map has no exits, so all of its floor is one island for svgq.py reach. That is no mistake: the south end is closed on the game map too.","applies_to":{"box":allb}},
{"id":"stairs","for":["decorator","reviewer"],"text":"14 straight corridors hold a real flight of stairs, each climbing 4 yalms. The treads are about 18 px long along the corridor and 12 px wide, with a sloping strip on each side, centred at: "+t+". I left plain floor there. The corner corridors and the other straight ones are flat.","applies_to":{"box":allb}},
{"id":"narrow-doorways","for":["decorator","reviewer"],"text":"Each hall and corridor is joined by a doorway of true width, about 4 yalms (6 to 7 px), where the game map draws the corridor open at its full width (rule in dungeon.html). The south corridor has three such doorways, at y 1184, 1248 and 1312, which the game map leaves out. The wall there is about 5 px thick in the data and is drawn as one line on the hall's side, so svgq.py doors says 'no line' at the five doors: they stand in the middle of their openings, four of them 3 px off the line.","applies_to":{"box":allb}},
{"id":"assault-seal","for":["decorator","reviewer"],"text":"The marker assault_seal at (964, 1387) lies outside the floor, past the closed south end at y 1374. The data has no floor there and the game map closes the corridor, so I drew none.","applies_to":{"box":[944,1360,976,1392]}},
{"id":"columns-left-out","for":["reviewer"],"text":"The drops that svgq.py drops lists are column bases, door frames and trim along the walls, not ledges. The four small traced diamonds in the halls are left out: the floor is flat there.","applies_to":{"box":allb}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 73/1 Zhayolm Remnants, round r0

There were no remarks and no findings.

## What I drew
- 20 square halls and 23 corridors, as on the game map, set on the positions of the data. All walls are built and straight.
- One floor on level 0. No level 1 and no dashed walls: the level 1 pieces are tops of walls and ceilings.
- Each hall opens to its corridors through a doorway of its true width (about 4 yalms). All five doors of the brief have an opening. The four dummy doors are closed walls.

## Moved or left out on purpose
- The wall between a hall and a corridor is about 5 px thick in the data. I drew it as one line on the hall's side, so corridor walls run up to 5 px further than traced.
- Left out: the bumps of the wall trim, column bases, and the four stray diamonds.
- The south corridor has three doorways across it that the game map does not show.

## Unsure
- The tone: the south corridor darkens in the middle of a flight, near (960, 1285), as it is the only floor far enough below the main floor (20.4). I left the heights as mapgen works them out.
- The marker assault_seal at (964, 1387) lies outside the floor.
- The narrow doorways follow the style guide and make the map look more closed than the game map, which shows wide openings.
''')
