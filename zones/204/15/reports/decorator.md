# Decorator's report, map 204/15 (Fei'Yin), round r0

No feedback and no findings were open.

## Drawn
- **Water**: a green pond colour in the three basins (northwest, northeast, southeast), as on the game map.
- **Stairs**: the west and the south flight, both from 0 to 16 yalm, fanned at the bends. The 3D view shows steps up to the cut and flat floor beyond, so no lines on the way past.
- **Pillars**: ten in the great hall, one in the southwest chamber, one in the east chamber, as small plain circles, from the height map. The game map does not draw them.
- **Exit label**: "Cloister of Frost" now stands east of the way past the exit, with its arrow starting where the drawn floor fades out. The way bends east there.

The game map prints no place names and draws no landmark besides the green basins, so there are no other labels.

## Not finished
- **The water does not show in the preview.** `floor-2`, `floor-3` and `floor-4` lie over the basins and hide it. The three `basin-floor-hides-water` entries in the handoff ask the cartographer to take them away.

## Unsure
- In the data the water surface covers only the rim end of each basin. I filled the whole basin, as the game map does.
- The pillars may be more than the editors want; they can go without loss to the rest.
- The round chamber at (800, 800) has a floor of hexagon paving. It is flat and the game map does not show it, so I left it out.
- The basins have no one-way arrow: the rim stands above the chamber floor, and I could not tell whether anyone can get over it.
