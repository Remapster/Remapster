# Cirdas Caverns (270/1), cartographer, round r0

There was no feedback and there were no findings.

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
- `reach`: the exits to Woh Gates, Dho Gates and Yorcia Weald and the dead end are cut off by cliffs or by the river. That is so in the game.
- `doors`: 11 entries, all of them rieve barriers (the ids from `_pim` on). They either have no line at them or a box wider than the tunnel. All 57 ordinary doors are open.
- `drops`: over 200 without a line. I looked at the start of the list, tallest first, not at each one. Apart from the five cliffs, those I looked at lie along the tunnel walls, where strips of ceiling remain.

## Unsure
- The preview shades the dead end at (1016, 1152) too pale and puts the cliff's shadow on the wrong side. The height map has the right heights, so I think the cause is outside the drawing. See `dead-end-tone` in the handoff.
- Whether pressing the southern loop together is better than letting it cross the frame.
- The two ends of the river are closed where its bed goes on into the rock.
