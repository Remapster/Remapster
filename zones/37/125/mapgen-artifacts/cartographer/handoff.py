import json
A=["decorator","reviewer"]
def e(i,t,b,to=A,**k): return dict(id=i,**{"for":to},text=t,applies_to={"box":b},**k)
h=[
e("no-exit","The data has no exit on this map, so the whole floor is one island and no wall opens to the outside. People only arrive, at the east portal (1122,1591).",[640,400,1408,1645],meant=True),
e("shut-doors","Doors that never open stand in shallow niches along the corridors and halls, 7 px (1.5 yalm) deep. The niches are left out and the wall runs straight. The west and east ends of the south corridor (x 832 and 1216) are such doors too, drawn as walls.",[832,700,1216,1450]),
e("doorways","Doorways between halls are 24 px wide, the width of the collision walls at the necks; the visible arches look narrower, about 16 px. The two doors at y 1472 are 28 px wide: the west one is door _11p, 27.6 px in the data, and the east one, which has no door in the data, was given the same width because it has the same shape.",[717,700,1331,1476],["reviewer"]),
e("portals","Both portals: the walkway between the two rails and the disc in the ring are floor (level 1, unseen plate in the data). The dark shaft round them is one pit (data-pit), closed along the walkway. The ring and its three struts are left to the decorator; the struts cross the pit but nobody walks them. The gaps between the six slanted plates round the shaft are closed to one hexagon. Door _j1e is the point in the middle of the west disc and has no wall.",[872,1518,1176,1640]),
e("ramps","Ledges end in the open where a ramp comes level with the floor. Ramps without steps: both sides of the north hall, two in each corner hall, four in each square hall round its middle platform, and one from each cross hall up to the great hall or the square halls. None has steps in the pictures.",[650,590,1398,1350]),
e("square-halls","The two square halls are not mirror images: the east one repeats the west one 192 px further east, as in the height map.",[842,1088,1206,1280]),
e("under-balconies","Dashed lines: the wall that stands back under the west and east balconies, and under the four upper corners of the square halls, where the low floor runs on about 10 px.",[698,954,1350,1222]),
e("north-hall-floor","The middle of the north hall is a floor 1 yalm lower, with a ledge on each side and a ramp at each corner. There is no game map to say if so low a step should have a line; it is drawn because people cannot walk up it.",[966,454,1082,570]),
e("small-rooms","The four small stepped rooms open only to the room between them. Towards the west and east halls they have windows over a sill of 1 yalm, not ways.",[763,900,1285,1084]),
e("marker-off-map","The marker map_to_a at (1122,1850) lies about 210 px south of the last floor. It was set by hand; no floor was drawn for it.",[1100,1830,1144,1870]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, cartographer, map 37/125, round r0

First drawing of the map. There were no findings and no feedback. All 18 areas have floor and walls, all built.

## Done on purpose

- The west half follows the traced corners; the east half is its mirror image. The two square halls and the two portals are shifted copies instead, as in the height map.
- Left out: the shallow niches of the doors that never open, bulges of about 3 px in the walls, pillars, and the traced pieces of the slanted plates and struts at the portals.
- Drawn as ledges: the sides of the ramps, the balconies, the terraces of the square halls and the sunk floor of the north hall.
- Each portal has a walkway and disc as floor, with a pit round it.
- The heights of the tone are not set. The map spans about 11 yalm, so its floor hardly changes colour.

## Unsure

- Doorways are 24 px wide by the collision data; the arches one sees are about 16 px.
- The sunk floor in the north hall is only 1 yalm lower. An editor may want it without lines.
- The slanted plates round the portal shafts are floor in the data. Whether people can stand on all six was not tried.
- The shafts are filled as pits because the pictures show a dark backdrop. The data has an unseen plate across each.
- The marker map_to_a lies far south of all floor.

## Checks

`svgq.py finish`: drops OK. Still listed, and looked at: ledges that end at ramps (loose ends), the door jambs (stubs), four ends at the doors at y 1472 that do meet a wall, one island because there is no exit, and door _j1e without a wall.
""")
