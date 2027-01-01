# Decorator, map 35/4, round r0, regeneration ticket of 2026-12-31

Only the five rings at the ends of the arms changed. The rest is as in the last run.

- **ticket-2026-12-31**: done in part. The rings were already strong, open towards their arm and on three legs. Their legs are now shorter. That they are the drawing of 35/2, and that the legs match 35/2 and 35/3, is not checked: those drawings are not in the sandbox.
- **F002**: fixed. The legs end 7 px (back) and 6.7 px (sides) from the wall line. In the preview all five rooms read as one.
- **F001**: partly. The comparison with 35/2 is still to do. The measures are in `handoff.json`, `arm-rings`.

## Drawn, the same in all five halls
- The middle: a square with four round lobes, as on the game map, on the true place of the ring and pillars. Inside it a small square for the device in the centre.
- The room at the end of the arm: the lift machine, a ring open towards the arm with three legs. The game map does not show it.

No water, stairs or labels: the map has no water, the slopes are ramps, and the game map prints no name but the title.

## Unsure
- Whether size, line, opening and legs of the rings are the same as on 35/2 and 35/3. Somebody who sees the three maps has to compare them.
- compose trims the ends of each ring back to the side legs, so the opening is about 10 px wide on the finished map, not the 7 px of `decor.svg`.
- The band round that ring may be open below. The walkable outline covers it, so nothing is drawn for it.
- The device in the centre is only a faint dot on the game map, and not in every hall. If it is too much, take out the five shapes `*.device`.
