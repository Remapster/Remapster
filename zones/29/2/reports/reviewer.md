# Review r0 of 29/2, Riverne - Site #B01

All 50 cells were looked at. The 16 walkable islands are complete and closed. On seven of them the rim was also compared with walkable.geojson, and it agrees apart from the notches, which are cracks about 5 to 8 yalm deep and are on the game map too.

There are seven findings: one medium for the cartographer (a hill line in the south that breaks off), four low for the cartographer, one low for the decorator, and one for `data`.

## Unsure

- **The way out.** The data has two zone markers (zones 31 and 25) but no exit. I could not tell from this folder whether they belong to this map.
- **How players get from island to island.** Nothing joins the 16 islands on foot in the data, and the map does not say how to move between them. The style guide lists signs for warps as not built yet, so this is no finding.
- **The flat sheets.** The surveyor treats the flat, invisible floor under each island as not floor. Nothing is drawn at most of the points sampled, and the game map ends at the same rims, so I agree; it was not tested in the game.
- **The hills of the central land.** The game map has a second line along the hills and a gap through the northern hill (H-8). The height map shows no such gap, so I accept the drawing as it is.
- **Severity of the broken hill line.** Nobody can walk there, so it misleads no player; it is medium because a line of the game map is plainly missing.

## The tools' output

- `lint`: eight loose ends, all at the cut of the data or where the game map's lines run out. Three of them are in findings.
- `reach`: 16 separate islands, all marked as meant; the reason holds.
- `drops`: the ones beside walked floor that I sampled lie in the cracks at the notches or just inside the rims. I did not go through all 584.
- `doors`, `labels`, `leaders`, `decor-check`: nothing to look at.
