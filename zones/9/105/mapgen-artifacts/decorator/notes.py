import json
W=["reviewer"];C=["cartographer","reviewer"]
json.dump([
{"id":"elevator","for":W,"text":"The round plate in the middle of the rift hall is drawn as the lift @094 and named Elevator (E-10). The lift's box is 8 yalm wide, as the plate, and the door _i9j at its edge stands at -32.5, the height of this floor, so the lift seems to come down here. Nobody confirmed it in the game. If it does not, only the name and its leader go; plate and pillars stay.","applies_to":{"box":[1004,1004,1044,1044]}},
{"id":"hall-rings","for":W,"text":"The three pale rings are the low steps round the lift, each open or closed as the texture and height maps show; people walk over them. The Elevator leader has to cross them and the hall's wall, as no free place for the name exists inside the hall. Known and meant.","applies_to":{"box":[980,952,1066,1066]}},
{"id":"stairs-at-exits","for":W,"text":"The stair lines beyond both exits to The Shrouded Maw are the first treads of the flights there. They lie on the fading piece of the way and fade with it.","applies_to":{"box":[883,1097,1165,1184]}},
{"id":"west-door-jambs","for":C,"text":"The door _i97 is 6.8 yalm (22 px) wide in a corridor of 26 px: 3D and texture show a frame of about 2 px on both sides at y 1008. The floorplan has no jambs there. Small; decide by R-07 whether they are worth drawing.","applies_to":{"box":[883,1003,909,1013]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 9/105, round r0

There is no game map, no feedback and no finding for this map. All shapes come from the texture map, the height map and the 3D views.

## Drawn
- Stairs: two flights in the north corridor, one each at the north end of the west and east corridors, the flight up to the warp platform, and the first treads beyond both exits.
- Rift hall: the round plate in the middle, its four pillars, and the low steps round it as three pale rings.
- Labels: The Shrouded Maw at both exits, moved so that each arrow starts where its way ends, and set a little apart from each other. Elevator, from the brief's lift @094.

No water, trees, one-way arrows or portals: the data shows none.

## Unsure
- Elevator: the data suggests that the lift comes down to this floor; nobody confirmed it in the game.
- The leader of Elevator crosses the pale rings and the hall's wall, more than the one line N-11 allows. There is no room for the name inside the hall.
- The warp platform has no name: the data gives none, and I could not tell where it leads.
- The frame of the west door (_i97) is about 2 px on each side and is not in the floorplan; it is in the handoff.
''')
