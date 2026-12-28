# Manaclipper, 3/0, round r0

This run goes on from the finished drawing. There were no findings and one new remark. The game has no map of this ship to compare with.

## Changed
- `platforms-closed`: followed. The boarding platforms at the two sides now have a line across their outer ends, at x 492 and x 1556 px, from y 896 to 1050 px. It is part of the deck's own line on each side, with the same class. The handoff entry `no-exits` said the ends were open on purpose; it now says they are closed, and why.

Nothing else in the drawing changed.

## Still so on purpose
- The rail's two traced lines are one line, on the outer edge. Across bow and stern it follows the rail, not the tips of the hull.
- The ends of the hull past the rail, the cabin and the two braces beside the bow have pale lines, as nobody reaches them. The cabin is closed, although it has two doors, as no path leads in.
- Beams, baskets and the mast have no lines; the handoff names them for the decorator.
- The step of about 0.6 yalm between the middle and the sides of the deck has no ledge: people walk over it.
- Door _030 got no opening: it lies under the open deck.

## Checks
- `lint` names two gaps at the braces. They end on the cabin's corners, so nothing is open there.
- `reach` finds only islands that the handoff says are meant. `doors` names only _030. `drops` finds nothing beside walked floor.

## Unsure of
- Whether the cabin should show its two doors as openings, though nobody can go in.
- The ticket names a change in `zones/3/0/settings.json`. That file is not in the sandbox, so I could not see what changed. I changed no settings.
