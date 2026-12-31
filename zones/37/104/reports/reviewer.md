# Review r0, map 37/104 (Temenos)

The hall, gates, ramps and discs are right. The arms round both discs are the one real fault.

## Routes

- West disc to east disc: G-10, G-9, G-8, hall (G-7, H-7, I-7), I-8, I-9, I-10. Clear all the way; ramp, rails and both gates read well.
- Hall to the two north gates (G-6, I-6) and to its west and east end (F-7, J-7): each ends at a wall line. The gates are shut and have no exit in the data, so this is right.
- West chamber beside the ramp to the west and south shelf: F-9, F-10, G-10. Looks open past the arm; in the data a beam at 84 yalm shuts it. Raised.
- West disc over the three arms to the shelves: G-10. Looks open; the arms are a step of 1.5 yalm and carry a fin. Raised.
- The same two routes in the east tower: I-9, J-9, I-10, J-10. Raised with the west ones.

There is no game map to lay beside the map.

## Unsure

- Whether somebody can drop from a disc beside a fin onto a west, east or south shelf. The data shows no way; only a try in the game tells. The two markers set by hand (915,1273 and 1139,1278) lie on these shelves, but they are not exact.
- Whether the shafts are pits or holes. The data has an unseen flat plate in both, at 60 yalm in the west and 76 in the east. I left them as pits, as the plate is no drawn floor; what happens to somebody who falls in is worth a try in the game.

## Checks

- `doors` flags _113: 24 px is the clear width between the jambs, as the traced lines show too. _11t is a trigger on the disc and needs no opening.
- `reach` calls the whole floor an island: right for an arena without exits (T-06).
- No labels: right, as no source names a place here (N-02).
- `drops` lists nothing at the arms. I found them by the heights `mg view` prints.
