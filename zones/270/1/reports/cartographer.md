# Cirdas Caverns (270/1), cartographer, round r0

One remark, no findings.

## Changed this round
- **two-doors-are-walls**: done. A wall stands across the way at both doors: at F-4 (`wall-3`, y 480) and at C-9 (`wall-4`, x 444). The way and the room behind each have paler walls, the rock inside the loop at E-3 too; their floor stays as it was.
- Both walls stand at the doors' own places in the data, (796, 480) and (444, 1152). The remark's points are about 14 px off, on the side people come from.
- No other wall moved. All other rock doors are open, also the one near (709, 1212).

The rest of this report is about the whole drawing.

## Drawn
- The whole cave as natural floor on level 0, with natural walls. The walls start from the traced lines. I joined their ends, checked each gap against the edge of the ground, and took out small hooks.
- By hand, from the texture: the ways to Woh, Dho, Moh and Sih Gates and to Yorcia Weald, the dead end at (1016, 1152), the root nest at (668, 1150) and the river.
- Five cliffs across tunnels as ledges, each at a climbing marker.
- The river as an outline with no floor in it.

## Moved or left out on purpose
- Left out: six short traced scraps (hanging roots, or pieces the hand-drawn walls replace), the ceiling strips, and the upper-level pieces the surveyor names as roots and ceilings.
- The southern loop is pressed together below y 1950 by up to 14 px. In its true place its south wall falls past the map's frame.
- The barrier at (1116, 928) has no line: the floor is level on both sides.
- The ways past the exits are set as not covered, so that all five look alike.

## What the checks still report
- `reach`: the exits to Woh Gates, Dho Gates and Yorcia Weald and the dead end are cut off by cliffs or by the river, and the two parts behind the shut doors by their walls. All are marked as meant in the handoff.
- `doors`: 13 entries. Two are the shut doors, `_pi5` and `_7i5`. The other 11 are rieve barriers (the ids from `_pim` on). They either have no line at them or a box wider than the tunnel. The other 55 ordinary doors are open.
- `drops`: 42 beside walked floor without a line, the tallest 5.2 yalms. I did not go through them again this round. In the last run I looked at the start of the list, tallest first. Apart from the five cliffs, those I looked at lie along the tunnel walls, where strips of ceiling remain.

## Unsure
- Whether the two walls should stand at the doors, as now, or at the remark's points, 14 px nearer to the open side.
- Whether pressing the southern loop together is better than letting it cross the frame.
- The two ends of the river are closed where its bed goes on into the rock.

## Settled
- The dead end at (1016, 1152) is now darker than the higher floor east of it in the preview, with the shadow on its own side. I took `dead-end-tone` out of the handoff.
