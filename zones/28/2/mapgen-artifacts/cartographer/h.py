import json
D=['decorator'];R=['reviewer'];B=D+R
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
H=[
e('unreached-north',B,'Nobody reaches the upper way north of the rubble at (1280, 812), nor the low way east of the crossing. Both are drawn to the end of the data with paler lines, further than on the game map. Their ends are open because the data stops there.',[1262,590,1394,819],meant=True),
e('unreached-south',B,'Nobody reaches the low way east of the fallen slabs at (1152, 1328), nor the upper way south of the crossing. Both are drawn to the end of the data with paler lines, further than on the game map. Their ends are open because the data stops there.',[1134,1325,1394,1458],meant=True),
e('blocks-need-rubble',B,'Rubble or fallen slabs block the way at (1280, 812), (1280, 704), (1152, 1328) and (1280, 1352). No wall is drawn there, only the change to paler lines. Rubble drawn at these spots would explain it.',[1134,690,1300,1360]),
e('fallen-slab',B,'A fallen part of the ceiling narrows the way here but does not close it. The way is drawn plain, as on the game map.',[800,808,840,836]),
e('closed-doors-by-great-hall',B,'The game map draws 12 small shapes beside the two ways to the great hall. In the geometry there are shallow recesses there; the one looked at in 3D, on the north side of the north way, holds a closed wooden door, and none has floor behind it. The wall is drawn straight past them, without the recesses. The shapes are left to the decorator.',[1228,904,1336,1146]),
e('pits',R,'The four squares at each of the two junctions are pits with a floor 2 yalm down that nobody walks on. They are marked data-pit though the brief lists their bottoms under floor nobody walks. Their outer corners touch the stepped corners of the junction, as in the data.',[1118,798,1186,1250]),
e('rock-doors',R,'The ways narrow to 16 px at the two rock doors, between the door frames. The upper-level pieces P1 to P4 of the brief are the tops of these frames, not floor, and are left out. The features _0rw and _0su are 1 px boxes in the wall beside the doors, not ways through; svgq doors reports them as walled.',[748,843,1045,870]),
e('passage-doorways',R,'Both ways to map 28/1 end in a doorway about 14 px wide, narrower than the corridor. The game map draws the corridor at full width.',[625,890,655,1160]),
e('ways-not-on-game-map',R,'The ways south of the rock doors, the store room and the hall at (1024, 1140) are reached floor that the game map leaves out.',[728,845,1072,1200]),
e('store-room-step',B,'The west part of the store room lies 2 yalm lower, hence the ledge. The stairs down are at the north end of it, about (786, 973). The bars at x 801 to 845 are shelves, which people walk round.',[731,962,850,1055]),
e('great-hall-stairs',B,'The ledge in the great hall is the front of a platform 1.2 yalm high, with short stairs through its two gaps at (1537, 970) and (1537, 1078). Wide stairs go down from the west part of the hall, about x 1430 to 1490. The game map draws neither.',[1388,933,1569,1115]),
e('hall-furniture',B,'Benches, tables and shelves in the halls are left out of the drawing. The floor runs under them.',[721,593,1071,1455]),
e('stairs',D,'The corridors have stairs, left as plain floor: before the six halls at y 743 to 761 and 1286 to 1306, before the inner hall at y 1030 to 1050, before the store room at y 918 to 938, before the great hall at x 1357 to 1385, and on the four climbs round the crossings (x 1222 to 1267 at y 832 and 1216; y 774 to 805 and 1222 to 1274 at x 1280; y 718 to 762 and 1286 to 1325 at x 1152; x 1165 to 1210 at y 704 and 1344).',[721,690,1392,1360]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Sacrarium, map 28/2: cartographer, round r0

There were no remarks and no findings. The whole map is new.

## What I drew
- All walls are built and straight, as the ground is laid stone everywhere. Small pillars and side recesses are left out.
- Doorways have their measured width, narrower than the corridors.
- The rock doors, the store room and the hall south of them are on the map, though the game map leaves them out.
- At the two crossings the upper way has solid edges and the low way is dashed under it.
- What nobody reaches beyond the rubble is drawn to the end of the data, with paler lines.
- The eight squares at the junctions are pits.
- Two ledges are not among the wall lines I was given or on the game map: the front of the platform in the great hall (1.2 yalm) and the short pieces beside its stairs. The ledge in the store room (2 yalm) was traced.

## Left out on purpose
- Furniture, shelves and the fallen slab in the north way.
- The 12 small shapes beside the ways to the great hall. I looked at one of the recesses there in 3D and it holds a closed door. The data has no floor behind any of them.

## What the checks still list
- `lint`: the narrow door frames beside corridor walls, and the open ends of the data.
- `reach`: the parts nobody reaches, now marked as meant.
- `doors`: `_0rw` and `_0su`, 1 px boxes in the wall beside the rock doors.
- `drops`: mostly furniture; the rest is rubble and the fallen slab.

## Unsure
- Pit or plain floor: the squares at the junctions are only 2 yalm deep, and the brief also lists them as floor nobody walks.
- The unreached ways go further than on the game map, which draws only their first part.
- The floor has one tone nearly everywhere, though the ways at the crossings lie 8 yalm above and below the main floor. I left the heights for the tone as mapgen sets them.
- The rubble has no line across the way. Without rubble drawn there, a player sees only the paler lines.
''')
