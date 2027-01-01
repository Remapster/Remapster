# Review r0, Fort Ghelsba (141/0), regeneration ticket

All 24 cells were looked at again, and the routes walked on the new map.

**The ticket is done.** Elevator has the type `door` now: small, slanted and pale (E-10). F002 is fixed. The decorator looked for a place nearer the lift and found none; `labelspot` agrees. The word and its leader stay where they were.

Nothing new was found, and no finding is open. F001 (height tones) stays accepted; the remark south-exit-arrow-off-terrace is still followed.

## Routes

- Ghelsba Outpost (E-8) to the south exit z3x6: F-8, F-9, G-9, H-9. Clear. The arrow starts beside the tunnel, not at its end, as the remark asks.
- Ghelsba Outpost to the north-east exit z3x4: F-8, F-7, F-6, G-6, H-6, I-6, J-6, J-7. Over three plank bridges and through the hut. Clear.
- Ghelsba Outpost to the lift: F-8, F-9, G-9, G-8, G-7, H-7. Clear; the label explains the platform.
- Lift to the east exit z3x2: H-7, I-7, I-8, I-9, J-9, J-8. Up the ramps and through the hut. Clear.
- Lift to the south terrace: H-7, H-8, the dashed tunnel, H-9, H-10, I-10. The terrace is a dead end, closed by its wall. Clear.
- North-east exit z3x4 to the lift terrace: J-7, J-6, I-6, I-7. Clear.
- Dead-end yard with a watchtower (G-9): closed all round, as on the game map.

## Unsure

- **Drops (H-6, H-7, I-6, J-6).** `stops.geojson` has drops from the terraces to the yards below. At the three spots looked at in 3D in the run of 2026-12-30 (not again in this review) a palisade stands along the edge, and the data has walls along most of the rest. So I asked for no red arrow. Nobody has tried it in the game; I did not look at every metre of the edge.
- **South exit (H-10).** The arrow ends at y 1255, not at about 1275 as the remark says, because Map #1 now stands under the name. I count that as followed.
- **Leader of Elevator (H-6, H-7).** It still crosses four lines, where N-11 allows its own building and one more. I accept it, as every nearer box crosses a wall or a grid line, or would only be about 13 px closer with the same four lines crossed. An editor may see it otherwise.
- **Height tones.** The upper terrace (60 yalm) and the top one (84) are nearly the same colour.
- **Watchtowers.** 13 of 14 are drawn; the one at 992,1208 is left out over the tunnel's dashes. The game map draws none.

## Checks

- reach: all four exits can be reached.
- lint: the eight loose ends are the doorways of four huts.
- doors: the four it flags are parts of the lift; no wall crosses its way.
- labels and decor-check: OK. leaders: only Elevator, see above.
- drops: one short edge of 2.6 yalm at 990,1098 has no line; it lies in the land beside the terrace, not on drawn floor.
