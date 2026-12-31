# Crawlers' Nest [S], map 171/3, round r0

- **g9-boulder-outline, done.** The boulder at G-9 has a closed natural wall line (`wall-19`) with bare paper inside, like the map's other eighteen free rocks. It is one main block with a small lobe to the north and one to the east, 19 by 18 px, its middle at (869, 1119). The remark says about (874, 1122) and 16 by 20 px; I followed the 3D view and the texture map, as it asks.
- **J-8, not brought over from the original.** The original's change to `floor-1`, `wall-tbe9d8` and `wall-t9e8ea` at px 1302,1056 is in the east tunnel, which rock closes in this zone (F001). I looked again: the 3D view shows solid rock from both sides, and the reached floor ends at x 1255. The ring's wall stays closed.
- Everything else is as it was.

## Checks

`lint`, `reach` and `doors` find nothing. `drops` lists 29 places beside walked floor with no line, the tallest 3.5 yalms at D-7 (566, 922). I did not look at them one by one: they lie outside what this alternate changes.

## Unsure

- H-8, about (1071, 1044): the data has an unseen wall in a small ring in the middle chamber, with floor inside. The 3D view shows a large cocoon hanging there and no rock on the ground. The brief does not list it as a difference from the original, so I drew nothing.
- J-8: the height map shows low ground under the rock at the tunnel's mouth. All else speaks for closed, but nobody has tried it in the game.
