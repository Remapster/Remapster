import json
B=lambda *b:{"box":list(b)}
n=[
("connected",["reviewer"],"The brief lists no exit, so svgq reach has nowhere to start and calls the whole drawn floor one island. All halls, chambers and corridors join, down to the sills of the lift shaft.",B(380,440,1660,1660),True),
("lift-shaft",["decorator","reviewer"],"The square is an open shaft (data-pit): looking down in the whole zone shows no floor below. The four diamonds in it are the lift platforms, one at the end of each corridor. The game's data has no floor for them; they are drawn from the picture and stay light. Each is a place for the label Elevator, if the lift is to be named (E-10).",B(976,976,1128,1128),False),
("lift-doors",["reviewer"],"_pme and _pmf are the boxes of the lift platforms and _pmh the gate at the shaft; svgq doors calls them narrow or without a line. The way onto each platform is open, 12 px wide.",B(1036,976,1128,1068),False),
("hall-dividers",["decorator","reviewer"],"A real wall parts each of the four inner halls, with one door in it. The game map leaves this wall out. The strips at its foot that the brief lists as floor lie inside the wall and are not drawn. The others are at (1308,828), (796,1276) and (1276,1308).",B(786,788,870,804),False),
("wall-piers",["reviewer"],"The square halls have a wall mass in the middle of each side, about 16 yalm wide and 5.6 deep, up to the ceiling; the long halls have one on each short side. The game map draws these walls straight. They are drawn on purpose, as people walk round them. One of many: the hall at D-4.",B(517,517,627,627),False),
("corridor-width",["reviewer"],"Corridors are drawn 18 px wide, to the outer edge of the sloping skirting, as on the game map. The walkable floor between the skirting is about 13 px. So the long strips the brief lists as floor behind a door are part of the corridor and no rooms. At doors and at the mouths of the halls the way narrows to its true 12 px.",None,False),
("diamond-crosses",["decorator","reviewer"],"The dark red cross in the middle of each diamond hall is plain floor here: it looks sunk 4.5 yalm, but the walkable floor runs flat over it. The drops that svgq names there are meant to have no line. The others are at (796,1052), (1308,1052) and (1052,1308).",B(1022,766,1082,826),False),
("east-gate",["reviewer"],"The niche in the east wall of the east hall is drawn closed. A zone marker lies behind it, at (1627,1054), but the brief lists no exit, and the picture shows no way on. If it is an exit, the wall has to be opened here.",B(1575,1030,1630,1075),False),
]
out=[]
for i,f,t,a,m in n:
    e={"id":i,"for":f,"text":t}
    if a:e["applies_to"]=a
    if m:e["meant"]=True
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, map 274/2, round r0

There was no feedback and no finding to answer.

## What is drawn

- 12 halls, 8 rings of four eight-sided chambers, the far west chamber, 4 diamond halls, the corridors between them and the lift shaft. All of it is laid stone: straight walls, laid floor.
- The shapes repeat, so I measured each kind once in the pictures and the traced lines, and a script (`scratch/build.py`) set them at their measured places. I then compared the result with the walkable floor, the texture map and the game map.
- The lift shaft is a pit with four light lift platforms.

## Different from the game map, on purpose

- A wall with one door parts each of the four inner halls.
- The walls of the square halls, and the short walls of the long halls, have the wall mass in their middle that people walk round.
- The inner halls step in at their long sides, as the outer ones do. The two or three small steps there are one slanted line.
- Doorways and hall mouths have their true width, narrower than the corridor.

## Left out

- The plinth ends behind the hall corners, the relief on the shaft wall, the low blocks and posts inside the halls.
- Small recesses in the west hall's west wall, and the low relief in the middle of the long sides of the outer halls.
- Any line round the red crosses in the diamond halls: people walk across.

## Unsure

- The niche in the east hall's east wall may be an exit: a zone marker lies behind it. It is drawn closed, as no exit is listed.
- The four lift platforms have no floor in the game's data. Their shape is from the picture.
- The corridors include the sloping skirting, about 3 px on each side, which people mostly cannot walk on.
""")
