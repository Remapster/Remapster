import json
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
D,R,E,S='decorator','reviewer','editor','surveyor'
json.dump([
e('closed-arena',[D,R],'A single arena with no exit in the data: the rim is closed all round, with no way past it and no exit label. That the whole floor is an island is meant.',[792,736,1248,1512],meant=True),
e('door-521',[D,R,E],'Door _521 stands between the terrace and the north hall. The wall is open there, 28 px wide. Whether the door ever opens in the game is not known. If it never does, a wall line belongs across it. Question for the editor.',[996,900,1044,924]),
e('north-hall-floor',[D,R],'The hall behind door _521 is floor with walls, no room: the data lists no room here. Its low wall ribs (about 1.3 to 1.7 yalms deep) are left out.',[996,740,1044,960]),
e('broken-ways',[D,R],'The west, east and south ways of the lower court break off in the air. A wall line closes each along the broken edge; this is no exit.',[792,1264,1248,1512]),
e('parapet-line',[D,R],'The rim is the inner face of the parapet. Its top and the rough rock outside are left out, although the floor data counts parts of them as reached: people walk only inside. The four bumps in the terrace rim are the feet of carved rock pillars.',[876,960,1164,1280]),
e('stairs-seen',[D],'Stairs seen, left as plain floor: the long flight on the stairway, about y 1100 to 1213, between x 1007 and 1033, going down to the south; the ends of the west way (x 801 to 820), the east way (x 1220 to 1241) and the south way (y 1486 to 1505), each going down outwards.',[796,1096,1244,1508]),
e('sand-corners',[D,R],'Two corners of the lower court are sand, natural ground with an uneven outer edge and no parapet. Trees and bushes grow on both in the 3D view.',[876,1352,1164,1428]),
e('pillars',[D,R],'The four small squares are pillars people walk round, with bare paper inside. They are no holes.',[948,1000,1092,1356]),
e('braziers',[D],'Six small braziers stand free: near (1001, 980), (1039, 980), (1001, 1060), (1039, 1060), (1001, 1284) and (1039, 1284). They have no wall line, being too small.',[996,976,1044,1288]),
e('left-out',[D,R],'Left out on purpose: the facade walls beyond the terrace, and the stair pieces, the walkway and the wooded rock far below the court.',[696,904,1384,1564]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 182/117, round r0

No remarks and no findings to answer. This map has no game map, so shapes come from the texture, the heights and the 3D views.

## Drawn
- North hall, terrace, stairway and lower court, each with its floor and walls. The rim is closed all round, as the data has no exits.
- Two sand corners as natural ground; everything else is laid floor.
- Four free pillars.

## Moved or left out on purpose
- The rim is the inner face of the parapet. The traced lines along its outer face are left out, as are those across the stairway and the door.
- The three broken ways of the lower court are closed along their broken edges.
- Left out: wall ribs in the hall, pilasters on the facade and corner posts of the parapet, all small; the facade beyond the terrace; everything far below.
- The drops `finish` still lists beside the floor are the tops of the carved rock pillars in the terrace rim.
- The unseen walls at the terrace corners, the sand corners and the broken ways all lie along a drawn wall.

## Unsure
- Whether door _521 ever opens. It is drawn open; if not, it needs a wall line (question for the editor).
- The arena takes up a small part of the canvas. The scale is given by the data; nothing was changed.
''')
