# Cartographer, r0, map 185/0

No feedback and no findings. The drawing is the original's (230/0); only the places in the brief's table and the exits are changed.

## Changed

| table row | what I did |
|---|---|
| 1 (Tanners' Guild) | Room removed. The stairwell from the street to the walkway stays; its back wall is closed, on the event's own wall line. |
| 2, 4 to 16, 18 (houses, manor, tavern) | Rooms removed. The street wall runs on across each door. The tavern has a new wall along its front. |
| 19, 21 (Westgate, Eastgate) and 20 (north) | A wall across the way where the walkable floor ends. The way behind stays, its side walls at half opacity. |
| 22 (Residential Area) | A wall across the opening; the short strip past it is removed. |

## Left as it was

- Row 3: the inside of the stable, behind a shut door. The game map fills the building with gold (R-06).
- Row 17: a niche too small to draw.

## Not sure

- Five walkways seem to have been reached only through houses that are gone. The brief does not call them unreached, so their lines are not paler. If the reviewer agrees that nobody gets there, they need `data-unreached`.
- compose draws the dashed sides of the three closed ways at its usual strength, so they look darker than the half-opacity pieces beside them. I found no way to change that from the drawing: longer side walls of my own were drawn over with the same dashes.
- `svgq reach` counts the town and the three ways as islands, as there is no exit. `handoff.json` marks them as meant.
- The 12 loose ends lint names were there in the original.
