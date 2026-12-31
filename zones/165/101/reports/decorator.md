# Decorator, map 165/101 (Throne Room), r0

There were no remarks and no findings. The map has no game map, so shapes and places come from the texture map, the height map and the 3D views.

## Drawn
- West hall: the eight-sided dais with its spikes, the six small pillars before it, two braziers.
- Throne room: the stairs up to the hall with their side walls, the emblem in the floor, two braziers.
- Terrace and bridge: two braziers, two flights of stairs.

## Left out
- Labels: nothing in the data names an area, and there is no exit. `labels.json` is empty.
- Water: there is none.
- Red arrows: `stops.geojson` has no drops, and the hall's ledge has stairs beside it (E-09).
- The two towers, the spikes on the parapet and the red ornament on the west wall (T-06).

## Unsure
- The emblem is flat. It is drawn because it is the main thing seen in the room; without a game map, nothing says whether it should be. If it is too much, take out `emblem` and keep the two rings.
- The two towers by the bridge can be seen from it. An editor may want them as landmarks.
- The pillars are drawn 8 px wide, a little larger than their shafts, so that they can be seen.
- The treads are 5 px apart, so each flight has slightly fewer lines than steps.
