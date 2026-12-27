# Castle Zvahl Baileys, 161/15, round r0

First drawing. There were no findings and no feedback.

## What I drew
- Four corner halls, four rotundas, the ways between them and the great hall. The walls are ruled along the edge of the walkable floor and checked against the texture and the game map.
- The plan repeats when turned by 180 degrees, so one half was drawn and turned.
- Each rotunda: its floor at -4, three balconies on the upper level, and the rotunda wall hidden under them.
- Great hall: four quarters at 4 yalm, the sunken cross at 0 with a ledge along it, and the hole in the middle.
- The two passages to 161/2 at (992, 749) and (992, 1235), about as far as the game map draws them.

## Left out on purpose
- All traced lines. Those in the great hall (y 960 and 1024) cross open floor, as the surveyor says. The rest are bits of rotunda rims, the ends of the two passages, or the hole's outline, which I drew anew.
- Thin posts in the halls, and ceiling ribs and door lintels.
- Openings for the listed passages at 20 and 24 yalm: they are above the ceilings.

## Checks
- `svgq finish`: lint, reach, doors and drops are all clear. It notes one drop near (1070, 1170) with a line just off it; it lies at the mouth of the south-east rotunda's way at -4, where the height map shows a lintel.
- I looked at the preview of the whole map, and close up at the north-west rotunda and the great hall. The other three rotundas are the same shapes mirrored or turned.

## Unsure
- Built or natural walls: the ground looks like rock, the shapes are ruled. I chose built.
- The upright rock sheets in the great hall could be walls that open and close in the game (surveyor's hall-stray-lines). They are not drawn.
- The hole is marked as one people drop through, from the marker, the surveyor's note and the floor seen below. I did not check walkable data of the map below.
- The four heights hardly differ in tone. That is the program's minimum range; I set nothing.
- The balcony edges show no soft shadow on the rotunda floor in the preview.

Two small helper scripts were run with plain `python3` instead of `./mgpy`; they only read and wrote files in this folder.
