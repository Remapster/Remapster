# Report: 99/4 Castle Oztroja [S], regeneration run, round r0

## Remark

| remark | what I did |
|---|---|
| north-way-fade (Bev) | Done as written. `floor-2` has the corners (986,544), (998,544), (998,576), (986,576), with `data-covered="no"`. In the preview both walls go on past the drop and fade out. `wall-9`, `wall-10`, `floor-1` and the line at y 588 are unchanged. This is also what F004 asks for. |

## The arena on the new data (#1012)

I compared the arena, its corridors and the way under the trap room with both trims, the floor data and 3D views. Most of the drawing fits. Two things changed:

| place | what I did | why |
|---|---|---|
| H-5, north end of the terrace | New line `wall-12`, and bare paper behind it | Rock blocks stand 5 yalm straight up from the terrace floor. Nobody gets onto them (F-05). |
| H-6, the two channels | `wall-t15382` and `wall-2` are closed outlines now, and the floor is cut out inside. `wall-1` and `wall-3` went into them. | The brief lists both as hollows with water (W-12). The decorator has to fill them. |

compose now shades the drops in the arena from the new heights. I added no shading and left the three heights of `mg tone` alone.

## Left as it was

- **Side houses:** they widen upwards. The drawn line is their foot, where people on the ground are stopped. The upper rim stands up to 7 px further in, so `measure.py drops` lists tall drops beside the line.
- **Drop to 99/2:** measured now, 6 yalm (61.8 to 55.8). The line stays.
- **Halls, side rooms, trap room, entrance corridor:** not changed.

## Checks

`svgq.py finish` says OK for lint, reach and doors. For drops it says NOT OK: two small ones have no line, 1.2 and 1.3 yalm, at (950, 686) and (1035, 686). They lie at the heads of the rock spurs beside the ramps, where a line would only clutter. The other listed drops have a drawn line close by.

## Unsure of

- **Water in the channels:** the pictures show dark, dry ground about 0.7 yalm deep. I followed the brief and W-12.
- **The blocks against the original:** I could not see the original's data. The brief lists changed objects at that place, but I cannot say that the blocks are new in this zone.
- **The way into the arena:** by the data people fall through the trap door. Nobody has tried it in the game as far as I know.
