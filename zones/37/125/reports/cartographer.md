# Report, cartographer, map 37/125, round r0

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
