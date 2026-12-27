# West Ronfaure, 100/0, rounds r0 and r1

r0 was the first drawing, with no remarks and no findings. r1 answers four findings.

## Changed in r1
- F004: the hole for Knightwell follows the water in the texture, with soft bends.
- F002: the short lines on the necks between the small hills lie on the steep rock, on every row of hills, with a gap of about 7 px where people can walk.
- F005: the west corner of the long field wall is at x 1040.
- F007: the two hills cut off by the end of the data are closed outlines without floor inside.

## What I drew
- The cliffs as natural lines along the foot of the rock, where the walkable floor ends, simplified by hand. The floor's edge runs on the same points.
- The city wall as built lines, inner and outer side as on the game map, open at both gates and at the arch to East Ronfaure.
- The hills inside the field, each with its own outline.
- The Outpost, two towers with their doors, and the larger ruined field walls.
- The floor is cut out round Knightwell for the decorator's pond.

## Different from the game map, on purpose
- The field south of the hills is drawn: the data reaches it through gaps between the hills. Its straight outer sides are the end of the data and have no wall.
- The rows of low hills are not closed ridges: people can walk over the saddles.
- The hall in the wall arm is open to Northern San d'Oria only.
- The land east of the two exits to East Ronfaure is left out, except the short ways.
- Ruined walls under about 24 px in all are left out.

## Unsure
- Whether players really get into the south field. It rests on the walkable data alone. If not, the map should end at the hills, as the game map does.
- The exit to La Theine Plateau has no separate way past it, as the floor there belongs to that south field.
- Two field wall corners, at (1040, 1424) and (1201, 1424), show in the pictures, but the walkable floor runs through them. Both are drawn as walls.
- Whether the ruined walls the game map leaves out are too many.

## Checks
- reach: every exit is reached except z2sa, which is meant.
- lint names free wall ends: ends of ruined walls, tower doors, the cut ends of the city wall and lines on steep necks. They are meant.
- drops still lists many places with no line: small steps inside the rock and on steep slopes, and the small ruins. I looked at the tallest of them, not at each one.
