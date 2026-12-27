# Survey of 9/11, Pso'Xja, regeneration run, r0

## Trims

One trim, `tower-floor`, not changed in this run: the two north rooms and their corridors up to the warps, all at height 0.

- `cut` 3 yalms over the floor: ceilings and upper walls.
- `notfloor` from 3.5 to 20 yalms: cornices and mouldings on the walls, with no way up.
- Three boxes past the warps, each with a `scenery` (takes its floor out of the count and the wall lines) and a `cut` (takes it out of the picture).

Checked again: the cover passes, 100% of the trim's target and of the floor that counts. The four places under "Floor no picture shows" are the hall with its arms and south room, the far end of the loop, and mouldings: all left out on purpose. Wall lines preview: 11 lines, no crossings or loose ends, the three corridors open.

## The regeneration ticket

The style guide of today asks for no change to the trim. What it means for the later roles is in `handoff.json`:

- `way-past-the-warps`: the measured sides of the corridors for 32 px past each warp, for the short faint piece the style guide now draws there.
- `south-corridor-lines`: where the traced lines stop short.
- `laid-floor-no-pits`: laid stone at one height, with no holes, pits, drops or stairs.

## Remarks

- `north-rooms-only`: followed. The round hall, its arms and the south room are out. The wings and the glacier passage are not in the 3D data of this map. The corridors to (1136, 864) and (1136, 928) px stay.

## Findings

None were open.

## Unsure

- Whether `north-rooms-only` ("everything past it goes") also rules out the faint 32 px past each warp. I read it as the hall, arms and rooms it names. The trim holds no floor there either way.
- The far end of the north-east loop, east of both warps to map 16, is cut as well. The remark does not name this piece. To bring it back, remove the `scenery` and the `cut` with box [284, 212, 300, 237].
- The corridors end at the warp positions the brief gives. How deep each warp's trigger reaches is not in the data here.
