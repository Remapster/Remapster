import re
s=open('scratch/draw.py').read()
s=re.sub(r" w\('ledge-2',.*?\)\]\),\n"," w('ledge-t92052',[(1128,1165),(1135,1167),(1140,1172),(1138,1179),(1142,1186),(1139,1193),(1127,1194)])]),\n",s,flags=re.S)
s=re.sub(r"\[w\('wall-t4c9ab'.*?1\)\]","[w('wall-t4c9ab',R[0],'',1),w('wall-16',R[1],'',1),w('wall-17',R[2],'',1)]",s)
s=s.replace("import sys\n","""R=[[(1154,1027),(1151,1032),(1154,1037),(1160,1037),(1163,1032),(1160,1027)],
 [(1150,1010),(1146,1012),(1147,1017),(1151,1018),(1154,1015),(1153,1011)],
 [(988,922),(986,926),(989,930),(993,929),(994,925),(991,922)]]
""")
s=s.replace('d="{d(f,1)}"','d="{d(f,1)} {" ".join(d(r,1) for r in R)}"')
open('scratch/draw.py','w').write(s)
import json
json.dump([
{"id":"crevice-pits","for":["decorator","reviewer"],"text":"The four closed shapes with data-pit are the mouths of deep crevices in the cave wall, 16 to 24 yalm below the chamber floor. The game map leaves them out as rock; they are drawn because the chamber floor really ends there. They are no passages. Each pit is closed at the narrow neck where the crevice goes on into the rock.","applies_to":{"box":[1092,982,1208,1264]}},
{"id":"crack-lines","for":["decorator","reviewer"],"text":"The two short lines that run out from each pit into the rock and end free are the cracks the game map draws there, laid along the true sides of the crevices. The loose ends lint names are meant. Nothing more of the crevices is drawn: no floor and no water.","applies_to":{"box":[1092,982,1208,1264]}},
{"id":"crevice-shelves","for":["decorator","reviewer"],"text":"The ledges beside the east and the north-west pit are real: shelves about 2 to 4 yalm below the chamber floor, at the pit's edge. The game map does not draw them. The north-west ledge is two shelves drawn as one.","applies_to":{"box":[1126,1164,1184,1204]}},
{"id":"standing-rocks","for":["decorator","reviewer"],"text":"Three small closed outlines are standing rocks people walk round, at (1157,1032), (1150,1014) and (990,926). The game map leaves them out. They are rock, not holes, and need no other landmark.","applies_to":{"box":[984,920,1165,1039]}},
{"id":"north-dead-end","for":["decorator","reviewer"],"text":"The way north at (1004,874) ends in rock, as on the game map. It is no passage.","applies_to":{"box":[980,868,1014,914]}},
{"id":"passage-ends","for":["decorator","reviewer"],"text":"The game map closes the six passages with a round end; they are open here because each leads to another map of the zone. The door at (1184,1088) stands inside this map, so the way runs on there without a line.","applies_to":{"box":[860,924,1200,1316]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Ghoyu's Reverie (129/4), round r0

There were no remarks and no findings.

## What is drawn
- One natural cave: floor `rm-f-floor_field`, walls `rm-s-wall`. The traced lines are classed as built, but nothing here is built.
- Six open passages with a short way past each.
- Four pits where deep crevices cut into the two eastern chambers, with the cracks of the game map running out from them.
- Ledges at the shelves beside the east and the north-west pit.
- Three standing rocks that people walk round.

## Left out on purpose
- The far parts of the crevices and the traced lines in them: rock nobody walks on.
- Piece P15, the top of a low rock, and the rock shelves the surveyor removed.
- The low sills in the doorways and small rocks along the walls, which `drops` still lists.

## Unsure
- Pit or hole: the data counts the crevice bottoms near the chambers as floor, but it leads nowhere and nothing shows that a player can fall in. They are marked as pits.
- The game map shows neither the pits, the shelves nor the standing rocks. If the editors want it plainer, these are the first to go.
""")
