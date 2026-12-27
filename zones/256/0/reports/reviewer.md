# Review r1 of map 256/0, Western Adoulin

Fixed: F001, F002, F004, F007, F009, F010. Accepted: F006. Open, all low and all for compose: F003 (free line ends cut off square), F005 (shadow in the lane), F008 (early fade of Big Bridge). Nothing new.

## Unsure

- **F006, Ceizak Battlegrounds:** the name keeps a line of text on each side of a grid line. I accepted the decorator's reason, as the land is too narrow for both lines in one row. Strictly, N-05 is not met.
- **Harbour west of the stalls (H-5):** the map follows the data to the avenue wall; the game map ends the harbour at about x 1078. Not raised.
- **Yards behind the Couriers' and Inventors' halls:** the data has walkable floor there that does not join the street, and the game map shows land. Not raised, and not checked in 3D.
- **South way to Rala Waterways (I-12):** a leader with a dot in place of an arrow is an exception to E-05, for a fair reason.

## Tool reports that are no findings

- `labels` names the north-west Rala Waterways for its box: only the empty corner touches the coast, the letters are clear.
- `doors`, `leaders`, `decor-check` and the loose ends of `lint` name the same spots as in r0. `drops` names 49 spots beside walked floor, one fewer than in r0; I did not look at each by itself.
