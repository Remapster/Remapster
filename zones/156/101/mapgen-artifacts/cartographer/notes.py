import json
A=['decorator','reviewer']
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
json.dump([
e('no-exit',['reviewer','editor'],'The data has no exit, so the rim is closed (T-06) and the whole floor is one closed arena. svgq reach calls it an island; that is meant.',[400,760,1650,1290],meant=True),
e('road-end',['reviewer','editor'],'wall-3 closes the road where the floor data stops. No wall stands there in the pictures: the open road goes on east, down more stairs. It is closed because the data has no exit here and a single arena has no opening (T-06). Editor: does something stop players on this road in the game, and where?',[1630,964,1652,1084]),
e('arm-ends',['reviewer','editor'],'wall-1 and wall-2 close the two short arms of the forecourt at x 1128, where floor and 3D shapes both stop. The data has no exit there. No wall is seen at these ends.',[1118,782,1200,1266]),
e('hall-rim',A,'The low rock along the foot of the hall wall, 0.5 to 1 yalm high and out of reach, is drawn as floor up to the wall, with no line of its own: it is under the height of a ledge (W-05), and the brief lists it as floor nobody walks. The toothed edge in walkable.geojson is this rock.',[649,768,1169,1280]),
e('colonnade',A,'The two closed arcs in the forecourt are the sill (0.87 yalm, too high to step on) with its square columns and arches. The way through is the gap in the middle, y 1006 to 1042. The columns are not drawn singly. The walk between the arcs and the parapet is floor.',[1191,807,1418,1241]),
e('parapet',A,'The line runs along the inner foot of the parapet. walkable.geojson also has the top of the parapet as floor; that is left out.',[1282,792,1642,1256]),
e('front-wall',A,'The front of the hall is drawn at x 1191, the face people see. The gap about 1 yalm wide behind it (x 1179 to 1191), which the data has as floor, is left out. The opening at y 992 to 1056 is door _4c2.',[1169,819,1191,1229]),
e('stairs',['decorator'],'Two flights of stairs, both left as plain floor: from the hall up to the dais, x 604 to 740, y 984 to 1064, with a sloping stone border on each side; and in the road, down to the east, x 1550 to 1588, y 974 to 1074.',[604,973,1588,1075]),
e('dais',A,'The dais is 5 yalm over the hall. Its edge at x 621 and the outer sides of the stairs (y 973 and 1075) are ledges, which end where the drop falls under half a yalm. People can drop from the dais into the side bays; the stairs in the same hall lead back up, so no red arrow (E-09).',[610,915,760,1133]),
e('throne',['decorator','reviewer'],'The throne stands at about x 490 to 540, y 960 to 1088 and is not in the drawing: it needs its landmark. The ground behind it is out of reach but drawn as floor, as the brief lists it.',[405,915,560,1133]),
e('braziers',A,'Ten braziers on stands, about 3 yalm high, are not in the drawing. Centres: (1224,954) (1224,1094) (1128,960) (1128,1088) (748,960) (748,1088) (676,960) (676,1088) (591,968) (591,1080).',[576,940,1248,1108]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: Throne Room [S], 156/101, round r0

No remarks and no findings were open. The map has no game map; shapes come from the height map, the texture map and the 3D view.

## Drawn
- One floor from the dais through the hall and the door to the forecourt and its road, with built walls all round.
- The dais edge and the two sides of its stairs as ledges.
- The colonnade in the forecourt as two closed arcs, with the way through between them.

## Moved or left out on purpose
- The traced lines are straightened. The small ribs in the hall wall and the nooks behind the throne are gone (W-07). North and south are drawn as mirror images, as the traced lines are.
- The parapet line follows its inner foot, partly by my own measuring, as the trace had only pieces of it.
- The low rock round the hall has no line: it is under 1 yalm and counts as floor nobody walks.
- The gap behind the front wall of the hall is left out.
- Left out: the traced lines of the outer rock, of the road east of x 1642, across the stairs and round two braziers.

## Unsure
- The road's east end (x 1642) is closed by a line, though the pictures show the road going on. The data has no exit, and a single arena has no opening (T-06). An editor may know where players are stopped.
- The west ends of the two short arms (x 1128) are closed for the same reason; no wall is seen there.
- All walls are drawn as built. The stone is rough and veined, but the shapes are straight and regular.
''')
