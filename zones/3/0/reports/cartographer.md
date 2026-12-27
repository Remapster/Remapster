# Manaclipper, 3/0, round r0

There were no findings and no feedback. The drawing was empty at the start, so this is a first drawing, made from the traced lines, the texture and height maps and the 3D view. The game has no map of this ship to compare with.

## Drawn
- The deck and the two gangways as one laid floor, with one built line round them. The gangways are open at their outer ends.
- The ends of the hull past the rail at bow and stern, the cabin, and the two braces beside the bow: with pale lines, as nobody reaches them.

## Moved or left out on purpose
- The rail's two traced lines are one line, on the outer edge. Across bow and stern it follows the rail, not the tips of the hull.
- The cabin's traced outline is a plain rectangle. It is closed, although it has two doors, as no path leads in.
- Beams, baskets and the mast have no lines; the handoff names them for the decorator.
- The step of about 0.6 yalm between the middle and the sides of the deck has no ledge: people walk over it.
- Door _030 got no opening: it lies under the open deck.

## Checks
- `lint` names two gaps at the braces. They end on the cabin's corners, so nothing is open there.
- `reach` calls the deck an island, as the map has no exit. `doors` names only _030.

## Unsure of
- Whether the cabin should show its two doors as openings, though nobody can go in.
- Whether the gangways should count as exits: the data has none there.
- The ticket names a change in `zones/3/0/settings.json`. That file is not in the sandbox, so I could not see what changed. I changed no settings.
