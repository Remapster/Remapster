# Gustav Tunnel, map 212/1, round r0

A run for a regeneration ticket. There were two remarks and no findings.

## Remarks
- **pits-smaller**: done. The side of the four corner hollows that faces the floor runs through the points the remark gives (wall-1 to wall-4). The sides against the rock stay. The floor goes up to the new line, and the chamber's walls run on along the rock to meet it. The unseen walls in the game's data lie within about 2 px of the new lines.
- **hollows-with-water**: done. The pit mark is off all four, and there is no floor inside. The handoff asks the decorator to fill them with the pond colour and takes back the older word about dry pits. Until then they show bare paper.

## Changed without a remark
- Four boulders on the chamber floors now have a closed outline with bare paper inside (wall-6 to wall-9). The last run left them out as rocks people walk over. Their sides rise 1.4 to 2 yalms at once nearly all the way round, they are 3 to 4 yalms high and 10 to 15 px across, and the rule of 2026-12-30 (W-08) wants such rocks drawn, also where the game map has none.

## Left out on purpose
- The end chambers past the two zone lines, as on the game map.
- The small holes high in the chamber walls.
- The low shelves along the tunnel walls at H-8 and I-8, which the brief lists as out of reach: too narrow for a line of their own (W-05).
- Low mounds, and one small rock about 5 px across at (1215,1083).

## Checks
`svgq.py finish`: lint, reach and doors are OK. Drops is NOT OK: it lists 14 beside walked floor with no line, the tallest 1.7 yalm. By their positions they are at the foot of the rock walls, on the low shelves and in the undrawn end chambers. They were judged from the list, the height map and the pictures, not each one in 3D.

## Unsure
- The boulders: the data of reachable floor runs over them, against the heights and the 3D view. Three were looked at in 3D; wall-7 at I-8 only in the height map and from above.
- The survival guide at (1433,857): in the tunnel, or in the undrawn end chamber beside it. Not looked at again in this run.
