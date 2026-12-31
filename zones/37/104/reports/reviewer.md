# Review r1, map 37/104 (Temenos)

The faults of r0 at the beams and shelves are fixed in both towers. Only the square rail ends (F003, low, compose) are open.

## Routes

- West disc to east disc: G-10, G-9, G-8, hall (G-7, H-7, I-7), I-8, I-9, I-10. Clear all the way; ramp, rails and both gates read well.
- Hall to the two north gates (G-6, I-6) and to its west and east end (F-7, J-7): each ends at a wall line. The gates are shut and have no exit in the data, so this is right.
- West chamber beside the ramp to the west and south shelf: F-9, F-10, G-10. Raised in r0; now the beam shuts it on the map too, and the shelves behind are paler.
- West disc over the three arms to the shelves: G-10. Raised in r0; now the disc is closed at all three beams, and its only way is the ramp.
- The same two routes in the east tower: I-9, J-9, I-10, J-10. Fixed with the west ones.

There is no game map to lay beside the map.

## Unsure

- Whether somebody can drop from a disc beside a fin onto a west, east or south shelf. The data shows no way; only a try in the game tells. The two markers set by hand (915,1273 and 1139,1278) lie on these shelves, but they are not exact.
- Whether the shafts are pits or holes. The data has an unseen flat plate in both, at 60 yalm in the west and 76 in the east. I left them as pits, as the plate is no drawn floor; what happens to somebody who falls in is worth a try in the game.

## Checks

- `doors` flags _113: 24 px is the clear width between the jambs, as the traced lines show too. _11t is a trigger on the disc and needs no opening.
- `reach` calls the whole floor an island: right for an arena without exits (T-06).
- No labels: right, as no source names a place here (N-02).
- `lint` lists eight stubs of 12 px: they are the ends of the beams' outlines, and right.
- `reach` lists the cut-off shelves as islands: right, as nobody gets there on foot.
