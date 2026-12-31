# Survey of 99/4, Castle Oztroja [S], round r0 of the regeneration

The arena, its corridors and the shaft under the trap door are in this map's data now. The map has two trims again, and the cover passes.

## The trims

**`upper`**: the halls and rooms as before, and the arena from above. Added to it:

- `exclude`: the arena's ground below 59 yalm, the corridor under the north terrace and the way under the trap room. They are counted in `lower`.
- `keep`: the middle platform and the two ramps. The cut tore holes in their steep sides.
- `notfloor` above 74.5 yalm in the arena: tops of the rock blocks on the terrace, ledges in the ring wall, spikes and back rims of the side houses. It takes 63 square map units out of the count.
- `drop`: the 17 rock cones outside the ring wall, of which the cut left loose rings.

The operations for the halls and rooms are the old ones. South of y 218 the picture is the same, pixel for pixel.

**`lower`** (new): the arena's ground at 56 yalm, the corridor under the north terrace, and the way under the trap room to the foot of the shaft. The terrace, bridges, side platforms, ramps, side houses and the trap room's floor are dropped, by ids looked up in this zone.

## Cover

Passed: `upper` 98.98 %, `lower` 99.07 %, all floor 98.44 %. No patch is listed under "Floor no picture shows".

## Wall lines

81 lines in `upper`, 33 in `lower`, with the default settings. The old gaps along the halls and the false line at the passage to 99/3 are still there (wall-line-gaps, passage-false-line). In the arena, `upper` misses some real edges, such as the rims of the side houses (arena-line-gaps). In `lower`, lines along the ragged edge of the ground under the side houses and ramps are no walls (solid-in-lower).

## Remarks and findings

- arena-in-data: done. The handoffs arena-in-no-map and one-trim are gone, and trap-door is corrected. The trim of the halls and rooms keeps its operations; only what the arena needs was added to `upper`.
- Findings: none were open for me.

## Unsure

- The original's trims are not in my folder, so I could not compare `lower` with the original's.
- The data counts some of the tops above 74.5 yalm in the arena as reached. I marked them as no floor from the 3D views: I saw only steep faces below them.
- Whether players can open the trap door or the doors `_2r7` and `_2r9`. The data does not say.
