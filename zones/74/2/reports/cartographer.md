# Arrapago Remnants, map 74/2: cartographer, r0

A correction of the finished drawing, for one remark. There were no findings.

- terraces-unreached: done.
  - `floor-4` and `floor-6`, the floors of the two terraces, are taken out.
  - `wall-t01149` and `wall-t50064` are split at the four points given. The part round each hall keeps its id and stays dark.
  - The part round each terrace, with its arc, is a path of its own with `data-unreached="1"`: `wall-1` (southwest) and `wall-2` (southeast). No point of the outlines moved.
  - `ledge-t01149`, `ledge-t50064` and the hall floors with their round ends are as they were.
  - The handoffs `terrace-west` and `terrace-east` now say that the terraces are not floor. Their `meant` mark is gone, as `reach` has no floor to report there any more.

Nothing else in the drawing changed.

## Checks
- In the preview both terraces are bare paper with pale outlines, and the halls and their round ends keep dark walls. The shadow below the round ends is gone, since there is no floor under it.
- `lint` finds nothing, and all four doors are open. `reach` reports only the connected area, marked as meant.
- `drops` lists the same five steps of 1 yalm at the arcade as before. They are on the terraces, which nobody reaches, so they get no line.

## Unsure
- Where a pale outline meets the hall wall, the preview shows about 2 px of it dark. The drawing splits exactly at the points given; compose adds this at the joint.

## Still true from the last run
- The small nooks at the columns of the crossing are straightened. The columns on the terraces, the pillars of the arcades and the backdrop beyond them are left out.
- The middle platform of the crossing, about 1 yalm high, has no line.
- The twelve joints of the corridors are short necks (F003); the game map draws the corridors at one width.
