import json
a=["decorator","reviewer"]
def e(i,t,b,w=a): return {"id":i,"for":w,"text":t,"applies_to":{"box":b}}
json.dump([
e("dividing-wall","The wall through the hall at I-9 is real, about 9 px thick, with door _7m3 as the only way through. The game map leaves it out. Drawn on purpose, as two blocks open to the land north and south.",[1097,1075,1135,1165]),
e("hall-steps","The hall at I-9 steps in towards the dividing wall on both long sides, about 4 yalm at a time. The game map draws a plain rectangle; the drawing follows the data.",[1080,1066,1152,1174]),
e("east-door","Door _7mu to 275/14 is open in the east wall. The game map draws a closed wall there; the zone's geometry has a corridor behind it.",[1196,1078,1240,1098]),
e("east-passage","In 3D a patterned slab stands across the end of this corridor at about x 1297, and no floor is seen right behind it. The brief lists it as a passage to 275/0, so it is drawn open. Please check that against 275/0.",[1280,880,1336,912],["reviewer"]),
e("red-cross","The dark red cross in the middle of the hall at I-7 is a pattern people walk level over. No ledge, pit or hole is meant, though the drops report lists its edges.",[1092,872,1140,920]),
e("door-ends","The corridors are 18 px wide and their end doors (_7mt, _7mv, _pmc) 12 px, so the way narrows by 3 px a side at each of them. Meant.",[1168,722,1192,734],["reviewer"]),
e("area-names","The group names North hall, Great hall and Four chambers are only the cartographer's own. No data names them: make no labels of them.",[768,728,1297,1253]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, 275/13, r0

First drawing. There were no remarks and no findings to answer.

## Drawn
- The hall at I-7, the hall at I-9, the four eight-sided chambers from F-9 to G-10, and the corridors that join them. All of it is laid floor with straight built walls on `floor-L0`.
- All four listed doors, and the opening for _7mu, 12 px wide.
- The ways past the six passages the brief lists, in `context`. Two of the six are the same doorway in the east wall of the hall at I-9.

## Moved or left out on purpose
- Corridor walls stand at the floor's edge, 18 px apart. Some traced lines follow the ribs 3 px further in, and some chamber lines the plinths along the walls.
- The four chambers have one shape.
- Small door frames (under 1.5 yalm), plinths, wall ornaments and the red floor pattern have no lines. The drops check still lists 31 spots of this kind with no line, up to 7.3 yalm at the middle of the red pattern.
- The dividing wall and the stepped sides of the hall at I-9 differ from the game map and follow the data.
- The east door's way is marked as not covered, so that its sides are solid like those of the other doors.

## Unsure
- The east passage (1296, 896): in 3D a slab stands across its end and no floor shows right behind it. It is drawn open, as the brief and the surveyor say.
- Doors _7mt and _7mv seem to open straight into halls of 275/10. The short way past each is drawn at the door's width.
""")
