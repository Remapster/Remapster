# La Theine Plateau, map 102/0, round r0

A run for a regeneration ticket. I went on from the last drawing and changed only what the six remarks ask for. There were no findings.

## The remarks

- **ledge-f7-close**: done. The ledge at F-7 runs on unbroken from (793,918) to (812,934), over the dashed cave way. The cave way is as it was.
- **gorge-tip-j7-close**: done. The two banks meet at (1290,888). The ledge round the tip is as it was.
- **ledge-e10-close**: done. The ledge ends on the rock wall at (715,1257). The ground south of it stays floor.
- **ledge-d4-pocket**: done, as `ledge-30`, from wall to wall. Its ends are 1 px from the remark's points, to lie on the walls.
- **ledge-c6-to-wall**: done. The ledge ends on the outer wall at (404,712).
- **crag-lines-out**: done, except for two ids. The six outlines are out, and the two thin walls stand exactly on the points given. The ids `chain-wall-1` and `chain-wall-2` could not be used: compose refuses the drawing with them, as an id must be a kind and a number. They are `wall-101` and `wall-102`, in that order.

## My own choice

- The floor had holes under the Crag, its four feet and the two ridges. I filled them, as floor under a landmark is floor (F-02) and a thin wall has floor on both sides (W-08). Without that, bare paper would show beside the landmark and the chains.

## The ticket

The exits' second lines, with the map's number, are the decorator's to place. In my preview, where the names stand at their starting places, some of them touch walls or each other. I moved no wall for them.

## Unsure

- If something looks for `chain-wall-1` or `chain-wall-2` by name, it will not find them.
- The south-east end of `wall-102` is less than 6 px from the rock wall, so compose joins the two. No way stays open between them.
- With the ledge closed, no way leads up to the ground at E-10. The data agrees. It keeps lines of full strength.
- From the last run: whether the basin at G-11 is really closed; whether the gorges at C-5 and E-8 should be pits.

## Checks

I looked at the preview of the whole map, and closely at each changed place. `reach` finds all six exits; the closed areas it lists are explained in the handoff. The new loose ends are those of the two thin walls. `drops` still lists many places without a line; I did not go through them again.
