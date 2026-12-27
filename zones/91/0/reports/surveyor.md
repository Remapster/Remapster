# Survey of 91/0, Rolanberry Fields [S], round r0

`trim.json` is unchanged. The ticket is about the names of waters and the drawn sea; neither comes from the trims. I checked the trims again and corrected the handoff.

## Trims

- **field**: all the ground. Trees and bushes are dropped, everything built is cut 3 yalms over the ground, and so is the rock over the three covered exits (Vunkerl Inlet [S], and Crawlers' Nest [S] twice). Cliffs, rock ledges and the pale ridges are kept whole. It shows 99.99% of its target.
- **rampart**: the walk on top of the fort wall in I-5 to J-6 and its stairs. It lies over the gate, so it needs a trim of its own. The tops of the two gate towers are cut. It shows 99.98% of its target.

The cover passes, and "Floor no picture shows" is empty. No `notfloor` or `scenery` is used. The tracing settings are the defaults.

## The ticket

- The data has no sea. New handoff `sea-not-in-data`: the empty ground outside the land is the end of the data, not a shore.
- The places in `water-names.json` and the sea under the names are for the later roles. That file is not in my folder, so I checked nothing in it.

## Corrected

- `ponds-no-water` was wrong: the data does mark all four ponds as water. It is now `ponds-are-water`.

## Remarks and findings

There is no feedback and no open finding for the surveyor. Three findings in `findings.json` are open for other roles: F009 (cartographer), F010 and F011 (decorator).

## Unsure of

- The floor inside the fort wall: the data counts it as reached, through door _2j1. It looks like terrain under a hollow wall, so I advise against drawing a room.
- The rampart trim gives 401 wall lines, most of them strays outside the fort. `city_shortest_line_yalm` 8 brings them to 166. I left the default, since I did not compare the short lines of the stairs and towers.
- Market Bridge is on the game map, but not in the data.
