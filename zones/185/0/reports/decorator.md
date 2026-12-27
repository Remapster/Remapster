# Decorator, 185/0, round r0

There were no findings and no feedback. The work is for the ticket (#350): E-11 and N-15.

## Changed

- Removed two more names with their leaders, because people enter these buildings on the original but not here (N-15): Count Caffaule's Manor and Chocobo Stables. Their shapes stay. The six shop, tavern and guild names went in the run before.

## Checked, nothing to change

- Behind the four closed ways (Westgate, Eastgate, north of Victory Square, Residential Area) there are no stairs, decorations, names or arrows. decor.svg is unchanged.
- The stairs at the old guild and at the manor's door lie on floor people can still walk, so they stay.
- The other 9 labels are the original's, unchanged. The map has no exit, so it has no exit label.

## Unsure

- Chocobo Stables: the data still has floor inside, but no door and no room, and the doors are shut. I read that as closed. If people can go in, the name should come back.
- South Auction House keeps its name: it has no door or room on the original either.
- The game map of this event prints no names; those that stay come from the original.
- The raised walkways with no way up that the surveyor asks about stay as drawn. No stairs of mine lead to them.
- `svgq.py labels` still reports Victory Square (1.2 px from the wall ends) and the slanted street names, and `svgq.py leaders` the auction house. All are as in the original.
