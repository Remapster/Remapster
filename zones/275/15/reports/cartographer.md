# Report, 275/15, round r0 (regeneration ticket)

- **wall-blocks-in-halls, done.** Six piers are now part of the wall line, each 32 px wide at the wall, with the floor following. Tips: square hall (636, 1014), (636, 1090), (598, 1052), (674, 1052); long hall (1047, 1052), (1186, 1052). They are 13 px deep, the west one of the long hall 14 px, as its given tip asks. The doorways are unchanged.
- **door-without-blots and F002, done.** The steps up to y 926 are gone. One short line stands on each side of door `_pmc` at y 929. The opening is 12 px, and the way beyond starts at the line and is 18 px wide.
- The two short lines are pieces of their own (`wall-tbcfc7.1`, `wall-t458d2.1`). Joined to the chamber walls, they made compose slant the sides of the way beyond.
- **ticket-2026-12-31, done**: it names the two remarks above.
- `svgq.py lint` calls these two lines stubs; they are meant.
- Nothing else in the drawing changed. `svgq.py finish` still lists drops in the halls with no line: small posts and the ornament at the piers' tips, left out on purpose.

Unsure of:
- `barriers.geojson` shows the piers a little wider at the wall than 32 px, about 44 px with the ornament at their feet. I kept to the remark's 32 px.
- I cannot see the other maps of the zone from here, so whether the points match those in 275/8, 275/9, 275/11, 275/12 and 275/16 is for the reviewer to check.
