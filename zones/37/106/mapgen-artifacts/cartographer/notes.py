import json
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
D,R,E='decorator','reviewer','editor'
h=[
e('no-exits',[D,R],'The map has no exit or passage in its walls: people come and go by the two teleporters, so the outline is closed all round and the whole floor is reported as one island.',[716,732,1332,1316],meant=True),
e('ledge-south-west',[D,R],'The south part of the sloping floor round the shaft lies between two big piers that reach to the edge of the shaft, so it is cut off. It is drawn as floor with full lines, as it belongs to the same open room.',[800,1250,928,1316],meant=True),
e('ledge-south-east',[D,R],'As ledge-south-west, in the east teleporter room.',[1120,1250,1248,1316],meant=True),
e('arches',[D,R],'The three archways (H-7, G-8, I-8) are drawn 24 px wide, the clear way between their piers. Door _115 is 46 px wide in the data because its box runs on into the piers; the 3D view shows a leaf of about 24 px. So "narrow" at _115 is meant.',[820,840,1228,1056]),
e('door-11v',[D,R],'_11v has no height and stands in the middle of the platform: it looks like the trigger of the teleporter, not a door. There is no wall for it.',[1160,1206,1208,1256]),
e('door-115',[D,R,E],'_115 is a real door, shut in the model, between the east hall and the east teleporter room. The west arch has none. It is drawn as an opening. Whether something in the event opens it is not in the data.',[1147,1028,1221,1056]),
e('shafts',[R,E],'Both open shafts are marked as pits (brown). The data has an unseen flat plane in each, at 60 yalms in the west and 76 in the east, and says players reach it, but no way on from there is known. Under the west one lies another teleporter room. If people can drop there and walk on, the west one is a hole (W-11). Please check in the game.',[800,1168,1248,1290]),
e('bridges',[D,R],'Bridge and round platform are floor that the models do not draw; they come from the floor data. The edge of the lower floor under each bridge is left out on purpose: a dashed line there would look like a bar across the way.',[828,1116,1220,1264]),
e('shaft-arms',[D],'Three narrow arms with dark crystal posts hold the ring of each platform, from the north-west, north-east and south. They are not floor and are not in my drawing. They could be landmarks: posts near (835,1212), (893,1212), (864,1268), and 320 px further east.',[800,1190,1248,1306]),
e('hall-ledges',[D,R],'Each hall has an upper way (80 yalms) and a lower floor (78). The lines are ledges; the gaps between them are smooth ramps, one at each end, without steps. No red arrow is needed, as the ramps are in the same hall.',[776,790,1272,996]),
e('shut-gates',[D,R],'The four alcoves have solid gates with no door or exit in the data: closed by a wall line at the gate.',[896,908,1152,1004]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Temenos 37/106, cartographer, r0

There were no remarks and no findings. The map has no game map, so all shapes come from the heights, the floor data and the 3D views.

## Drawn
- Two halls, mirror images of each other, joined by an archway. In each, ledges part the upper way from the lower floor, with a ramp at both ends.
- Two teleporter rooms of the same shape, each with a bridge and a round platform on the upper level, over an open shaft marked as a pit.
- All walls are built: the floor is laid tile throughout.

## Moved or left out on purpose
- The traced lines across the three archways are gone. The openings are 24 px, the clear way between the piers, not the 46 px of the data's door box.
- The teleporter rooms' outer walls come from the floor data, as the traced lines lack them. The corridor walls moved out about 4 px to the foot of the wall.
- The posts deep in the shafts are left out, and so are wall bulges half a yalm deep and small nooks behind the posts.
- The four shut gates are wall lines.
- The arms that hold the platforms are left to the decorator.

## Unsure
- Whether people can drop into the shafts and walk on. If so, the west one is a hole and not a pit.
- Bridge and platform rest on the floor data alone; no picture shows their surface.
- Whether door _115 stays shut for part of the event.
''')
