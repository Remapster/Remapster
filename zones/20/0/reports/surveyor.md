# Promyvion - Mea (20/0), r0

One trim, `ground`. The walkable floor is one level, so no second trim is needed. The cover passes: 99.5 % of the floor shows (55 % with nothing removed).

## What is removed, and why

- **Cut at 10 yalms**: two storeys of floating land at 20 and 40 yalms. Nobody walks there.
- **Trees dropped**, crowns and trunks: they took the cover down to 95.4 %.
- **The Spire of Mea kept**: the game map marks it, and it hides no floor.

The remaining 0.5 % is hidden mostly by small pillars and ruins, which stay.

## Floor no picture shows

Four patches of 20 to 45 square map units, all at -20 yalms: scenery below the map that nobody reaches. Left as they are.

## Wall lines

The outlines of all five islands come out whole. Jagged strays remain at grass patches. I tried `city_shortest_line_yalm` 8, `shortest_line_yalm` 16 and `cliff_drop_yalm` 3: they removed 8, 9 and 0 of 69 lines, so the defaults stay.

## Remarks and findings

None this round.

## Unsure

- The scenery at -20 and -40 yalms stays in the picture. It hides nothing, but it looks like floor (`lower-scenery`). A drop would take it out if it misleads the cartographer.
- The land round the Spire looks like floor, but the data has none there (`spire`). Whether to draw it is for the later roles.
- The game map shows only blurred green areas, with no shapes to compare the floor with.
