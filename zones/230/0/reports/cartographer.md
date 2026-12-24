# Southern San d'Oria, 230/0, cartographer, r1

The map is drawn new from the traced lines, with straight lines and few points. `scratch/build.py` holds every shape and writes `out/drawing.svg`.

## Round r1

- **F041**: fixed. Both lanes over the arcades end on a closed balcony above Victory Square. In r0 I had taken them for stairs down to the square.
- **F036**: fixed. The west garden and the planter strip show the natural ground colour.
- **F038**: fixed. The floor follows the wall round the four gate posts.

Nothing else was changed.

## The remark

- **tanners-one-room**: done. Rooms 326 and 327 are one outline, open at the corner where doors _6e6 and _6e7 meet. The walkway is one bar with one edge line. The texture shows real planks at both ends, so the bar runs through them and no small pieces are left.

## Earlier findings, kept fixed

- F001: the arcades are a bar over the street; three ways lead under each, and both Ronfaure exits are reachable.
- F007, F016, F029: no kerb brackets, specks or stray bits.
- F006, F017: walls meet, and the stable square is closed.
- F010: the walkway on the west face of the block is drawn.
- F011, F013: walls under the bars are only dashed, with no solid copy.
- F028: the residential exit is open between its gate posts.

## Moved or left out on purpose

- Buttresses, benches, planters, stalls, the monument and porch posts have no lines. The buttresses beside the two Ronfaure gates are drawn, as on the game map.
- The street wall at the Tanners' Guild is one straight line, up to about 2 yalm off the wall in places.
- The tavern's front wall follows the game map, behind the balcony.
- The stables are gold on the game map, so room 328 has no outline.
- The auction hall's front is one straight line, without its niches.
- The low wall before the raised strip on the way to the Residential Area is left out.

## The checks

- `reach`: all four exits are reachable. It still lists small islands: corners beside room outlines.
- `lint`: the loose ends are ledges and stair walls that end in the open.
- `doors`: "no line" is mostly the second door of a pair, 3 to 4 px behind the opening, the manor's inner doors, the stable door and the tavern's ground door.
- `drops`: most of what is left is tree crowns, stalls, posts and furniture. I looked through the street list, not at every row of the walkways list.

## Unsure

- The tavern: whether its ground floor should show in front of the balcony wall.
- The Tanners' walkway: its middle bulge is on the game map, but the remark asks for a simple shape.
- Lawns in the natural ground colour inside built walls.
