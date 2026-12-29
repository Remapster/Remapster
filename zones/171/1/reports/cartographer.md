# Cartographer, 171/1 Crawlers' Nest [S], round r0

No feedback and no findings were open. The drawing is the original's; only the places below changed.

## Changed

- **Middle chamber (row 1)**: the old ledge at the end of the north-east tunnel is replaced by an upper floor: rock shelf, plank loft, top of the wine press and the ramp down to the chamber floor. The chamber's wall under the shelf is on `walls-hidden`. The wall beside the ramp now takes in a small bay of walked floor.
- **Boulders gone**: five outlines and their floor holes removed, in the west, north, middle and south-east chambers.
- **Decks of the west, north and south-east chambers (rows 2, 3, 4)**: ledges along their high edges, open at the ramps.
- **Crossing (row 7)**: the bend south of it is redrawn after this map's rock.

## Left as it was, on purpose

- Rows 5, 6, 8, 9, 10, the deck in the middle chamber and the niche of row 7: low decks, plain floor.
- Rows 11, 12, 13: posts, sacks and goods, too small to draw.
- Barrel racks, shed fronts and the south loft of the middle chamber: furniture or out of reach.
- Exit and passages: same places as before, all open.

## Moved on purpose

- The ramp is drawn about 7 px wide; it is about 3 px in the data.

## Checks

- `reach`: the exit and both passages are open, no islands.
- `lint`: two loose ends, both at the ramp of the west chamber's deck, meant.
- `doors`: reports "no line" at all 7 doors. They stand in the tunnels, which are open there; unchanged from the original.
- `drops`: many are still listed. I looked at those in the table's places and read through the longest entries of the rest of the `nest` trim, not every one. Most of the tallest in `loft` lie outside the middle chamber, where the surveyor says not to use that trim.

## Unsure

- Whether the deck edges are wanted. The game map has none; W-05 asks for them.
- Whether the middle chamber's deck should have its short edges of 1.3 to 1.7 yalm too. I left them out, as the spot is already full.
- Whether the top of the wine press should be floor or only the decorator's landmark.
- The crossing's bend leaves the game map's line by up to about 11 px.
