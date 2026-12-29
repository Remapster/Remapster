# Decorator report, 93/16 Ruhotz Silvermines, rounds r0 to r2

There was no feedback and there were no findings to answer.

## Result

`decor.svg` has no shapes and `labels.json` no labels, on purpose.

- **Water:** none in the data, none on the game map.
- **Landmarks and decorations:** the game map draws only the outline of the floor. By T-06 an arena shows only the scenery the game map draws.
- **Stairs:** none found in the texture and height maps. The ways in slope, and each hoist deck has a plain ramp.
- **One-way arrows:** none. As drawn, no way leads up to the two terraces, so nobody comes to the drop. In the data the ends of their edges count as walkable both ways, by the cartographer's reply to F003.
- **Labels:** the game map prints no name but the title, which mapgen adds. There are no exits to other zones, and passages get no name (E-04).

## Checked

I looked at the game map, the texture and height maps and the preview of the whole drawn area. `decor-check`, `labels` and `reach` report nothing.

## Unsure of

- The two hoist decks and the rubble heap in the arena are large enough to find one's way by. The game map leaves them out, so I did too. The reviewer or the editors may want them as plain outlines.
- Whether the zone's other maps have a one-way arrow at such terraces. I cannot see them from here.

## Round r1

The cartographer added `ledge-3` and `ledge-4`, the fronts of the two lower terraces. They touch nothing of mine, and by the cartographer's note they need no one-way arrow. The decor, the labels and the handoff are unchanged. I looked at the new preview, and the three checks again report nothing.

## Round r2

`ledge-1` and `ledge-2` now run from wall to wall, `ledge-3` and `ledge-4` are gone, and the sides of the four ways past the map are solid. None of it touches the decor or the labels, which are unchanged. New in the handoff: `terraces-no-arrow`. I looked at the new preview. `decor-check` and `labels` report nothing; `reach` lists only the two terraces, which the cartographer marked as meant.
