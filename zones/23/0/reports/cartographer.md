# Report, 23/0 Spire of Vahzl, round r0

## Remarks
- **own-rim**: done. The rim (`wall-1`, `wall-2`) and the edge of `floor-1` now follow the ground in this zone's height map and texture. West: redrawn from y 838 to y 1103. East: redrawn from y 949 to y 1121. The neck is about 61 px wide at its narrowest, 94 px before.
- The rest of the rim already followed the ground and keeps its points. The platforms, steps, gates and the south way are unchanged.

## Left out on purpose
- Three clefts in the edge, near (936, 912), (954, 1086) and (926, 1110), are narrow nooks (W-07). The floor runs over them.
- The fringe of the ground is drawn as a simple line, so single tips stand a few px outside it.

## Unsure
- The rim follows the visible edge of the ground, as on the original. The walkable floor ends up to about 30 px further in, at unseen walls (`stops.geojson`). No second line is drawn there.
- The brief's table of differences lists nothing, though the ground differs. Other differences may be missing from it too; I saw none in the arena.

## Checks
`svgq.py finish`: lint, reach, doors and drops are clear. The door _0n0 has no line, as on the original.
