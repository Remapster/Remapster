# Review r0 of map 230/0, Southern San d'Oria

All 58 cells were looked at. Six findings: three for the cartographer (one high, one medium, one low), three for compose.

## What I am unsure of

- **Rooms have no floor colour.** The sheets under R-01, R-03 and R-04 show rooms in the colour of laid floor; on the map they are bare paper, because the room class has no fill. No guide text asks the cartographer to fill them, so I raised it for `compose`. An editor may have meant it so.
- **The balconies at the ends of the upper lanes.** That the lanes do not lead into Victory Square is certain (heights, 3D view, walkable data, game map). Whether the end is drawn as a small balcony over the square, as on the game map, or simply closed at y 1190 matters less; I asked for the balcony.
- **Victory Square's label** lies over the top treads of the lawn steps and 1.2 px from four ledge ends. I accepted it: the game map prints it there and I found no other free place.
- **Raimbroy's Grocery's leader** crosses four lines, more than N-11 allows. I accepted it: the room lies inside the ring of streets, and the line follows the game map's route.
- **The platform west of the block in Squire Alley's ring** can not be reached. I left its lines at full strength, as F-03 speaks of a whole part of a map.

## Tools

- `lint`: the loose ends are ledge ends at stairs and ramps, or walls between flights; none is a gap.
- `reach`: the islands are back parts of rooms and the four gate posts (one finding).
- `doors`: those with no line are the second door of a pair inside one opening, or lie under the stables' gold.
- `drops`: the ones I checked are walls, roofs, lawns' edges and steps, except the two lane ends. I did not check all 179 one by one.
