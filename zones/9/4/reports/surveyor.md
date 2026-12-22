# Pso'Xja, map 9/4: survey

First run: no notes and no findings to answer.

## Layers

- `cross`: the picture the game's map draws. Four arms of square rooms, and the round hall between them, all at about -16 yalms. One cut at -14 takes the ceilings, the roofs of the four lift cages and the walls from 2 yalms up. A cut at 3 yalms over the floor was tried first: wall mouldings (-12 to -10) still hung over floor edges, and the lift rooms showed the inside of the lift machinery.
- `pit`: the foot of the round hall, at -32, which lies under the hall's ledges, bridge and platform. One cut at -20. It also shows the four lift shaft bottoms (-20 to -19), which lie under the cages.

## Cover

Passes: cross 0.9997, pit 0.9966, whole floor 0.9865.
In no layer's target: 0.0123 of the floor, nearly all of it thin strips at +16 to +20 along the room walls. That is over 30 yalms above this map's rooms, at the height of the next storey, so it was left out, not marked `notfloor`.

## Wall lines

Previewed on both layers with the default settings. `city_deepest_line_yalm` 20 closes the hall's circle in `cross`, but draws the wall of the pit across the passage mouths, so it was not kept.

## Unsure

- The shaft bottoms count as walkable floor in the data. They look like the space under a lift, not a place people go. They are shown in `pit` and not marked `notfloor`; dropping them from the drawing is reasonable.
- The data has an invisible floor at -16.8 across the hall. Whether players can really stand on it, over the pit, was not settled.
- The +16 strips were judged by height and place only.
