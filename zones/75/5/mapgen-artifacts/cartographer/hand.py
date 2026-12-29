import json
D,R='decorator','reviewer'
def e(i,w,t,b,**k): return dict(id=i,**({'for':w} if w else {}),text=t,applies_to={'box':b},**k)
json.dump([
e('low-hall',[D,R],'The north part of the hall lies about 4.5 yalms under the south part. The ledge at y 996 and the line round the platform are real drops the game map leaves out. No stair or ramp leads down or back up, so svgq reach reports the low part as an island. Whether players ever get down there is not known; if they do, it is a one-way drop.',[962,934,1086,996],meant=True),
e('main-floor',[R],'The rest of the map is one connected floor. The map has no exits, so svgq reach calls it an island too.',[931,953,1117,1213],meant=True),
e('platform-hole',[D,R],'A round platform at 6 yalms, reached by the ramp from the south, with a shaft down to -6 inside. The ramp ends in the middle of the shaft. It is marked as a hole because the walkable data has floor at its bottom; I found no way on from there, so it could also be read as a pit (W-11, W-12). The ring is drawn about 1 px wider than it is, to stay readable, and the bulges at its four corners are left out.',[1004,953,1044,996]),
e('door-walls',[R],'Between chambers and corridors the data has two wall faces about 5 px apart, with a short doorway between. Each pair is drawn as one line with an 8 px opening, so walls there stand up to 3 px off the data. The game map draws no narrowing at these places; the doorways are real (R-06 of the dungeon page).',[931,1085,1117,1196]),
e('niches',[D,R],'Shallow recesses with closed doors, about 2 yalms deep, are left out as on the game map: at (960,1088), (1088,1088), (1024,1215) and on both sides of the two side chambers.',[928,1086,1120,1216]),
e('corridor-stairs',[D],'Stairs in the corridor, from about y 1112 to 1128 across its whole width, going up to the north from 0 to 4 yalms. Left as plain floor. The way onto the platform further north is a ramp.',[1012,1110,1036,1130]),
e('pads',[D],'Raised pads about 1 yalm high with a blue disc, not water: centres near (960,1120), (1088,1120), (1024,1184), (982,1013) and (1066,1013). No lines drawn; the game map shows none.',[960,1000,1100,1196]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bhaflau Remnants, map 75/5, round r0

First drawing. There were no remarks and no findings.

## Drawn
- The hall, the corridor, the south chamber, the two side chambers and the two passages, as laid floor with built walls. The outline follows the game map, placed by the data.
- Three things the game map leaves out: the drop across the hall at y 996, the round platform with its ramp, and the shaft inside it.
- Openings at both doors, and at the four doorways of the side passages.

## Moved or left out on purpose
- Double wall faces at the doorways are one line, up to 3 px off the data.
- The platform's ring is about 1 px wider than it is.
- Left out: the balcony north of the arcade, the recesses with closed doors, column bases, broken columns and metal arms. The drops the check still lists are these, and a step inside the shaft.
- `_23x` is a trap door or lid in the floor: plain floor, so the door check finds no line there.

## Unsure
- Hole or pit: the shaft is marked as a hole, as the walkable data has floor at its bottom, but I found no way on.
- The low part of the hall has walkable floor, but no stair or ramp to it. It is drawn at full strength, not as unreached floor (F-03).
''')
