# Survey of 9/11, Pso'Xja, round 2

## Layers

One layer, `tower-floor` (the name is kept from round 1): the two north rooms and their corridors up to the warps, all at height 0.

- `cut` 3 yalms over the floor: ceilings and upper walls.
- `notfloor` from 3.5 to 20 yalms: cornices and mouldings on the walls, with no way up.
- Three boxes past the warps, each with a `scenery` (takes its floor out of the count and the wall lines) and a `cut` (takes it out of the picture; `scenery` alone left it there).

Cover: passes, 100% of the layer and of the floor that counts. Wall lines preview: 11 lines, no crossings or loose ends, the three corridors open at their warps.

## Notes

- `north-rooms-only`: done. The south corridor ends at (248, 232), the warp at (992, 928) px. The round hall, its arms and the south room are gone. The wings and the glacier passage were never in the 3D data. The corridors to (1136, 864) and (1136, 928) px stay.

## Findings

None were open.

## Unsure

- The far end of the north-east loop, east of both warps to map 16, is cut as well. The note says "up to the warps" but does not name this piece. To bring it back, remove the `scenery` and the `cut` with box [284, 212, 300, 237].
- The corridors end at the warp positions the brief gives. How deep each warp's trigger reaches is not in the data here.
