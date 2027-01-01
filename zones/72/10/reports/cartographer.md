# Alzadaal Undersea Ruins, map 72/10: cartographer, r0

One remark, no open findings. Only the low terrace south of the hall changed.

## Remarks

- `ticket-2026-12-31`: done. The three outer walls of the low terrace (`wall-tc3dc1` in the west, `wall-9` along the curve, `wall-t95597` in the east) have `data-unreached="1"` and come out at half strength in the preview. The ledge, the walls of the hall and the floor are as they were, and there is no arrow. No line was moved.

The handoff said that people can drop down to the terrace and that an arrow might go there. Both are corrected.

## What the checks report

- `lint`: nothing.
- `reach`: the exit and the low terrace. Both are meant, see `exit-doorway` and `hall-ledge` in the handoff.
- `doors`: "no line" at _202, as the lines end just outside the width it searches. The opening is there.
- `drops`: 14 places of 1 yalm, at the foot of the south wall and round the teleporter platforms, and 4 with a line just off. None needs a line.

## Unsure

- The two pillars on the terrace keep their full lines, as the remark names the outer walls only. By F-03 alone they would be pale too. Whether the Remnants maps have them pale I cannot see from here; all twelve maps should do the same.
- Where each pale side wall meets the ledge, at (971, 1086) and (1077, 1086), about 2 px of it still come out dark. compose does this when it squares the corner of the hall's wall. It hardly shows at the map's own size, and the other maps of the zone may have it too.

## As before

- The doorways at their true width, the ledge and the two pillars are more than the game map shows.
- The balcony south of the arches and the turn to the west past the exit are left out on purpose.
