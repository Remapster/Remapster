# Review r0 of map 103/0, Valkurm Dunes

All 74 cells looked at. No new findings, none open.

## What the ticket asks for

- **The sea's name.** SEA / OF / ZAFMLUG stands where the game map prints it, one word to a line. `water-names.json` is not in my folder, so I could not compare the numbers: the decorator's note says position and line breaks are taken from it.
- **The sea under it.** The shape `sea-zafmlug` runs under the name to the left and bottom edges of the map (0 and 2048 px), and `sea-west` to the left edge. In the finished map both fade out toward the open sea and the edge, as S-05 asks, so the southwest corner shows bare paper.

The map has no other named water. The remark `selbina-label` is still followed.

## What I am unsure of

- **Grid lines through two names.** y 1600 touches OF in the sea's name, y 1216 the foot of Selbina. The given position (N-14) and the editors' remark go before N-05, so I raise neither.
- **The coast past the end of the data.** The headland southwest of Whitebone Sands and the south side of the Selbina peninsula lie further north than on the game map. The height map has sea bed where the game map has the headland's land; for the peninsula I go by the cartographer's word and the data on its west side.
- **The west sea.** The game map shows none there. How far it goes north and south is not known; it fades out on both sides.
- **The palm in J-8.** The foot of `palm-southeast-3` stands very close to the cliff line without touching it.

## What the checks print and why it is fine

- `reach` and `doors`: nothing to look at.
- `labels`: only the two grid lines above.
- `lint`: 11 loose ends: ledges people walk round, and cliffs and coasts that end at the sea or the map's edge.
- `leaders` and `decor-check`: the leader of Outpost ends in the guard house, which has no room, and the house lies on its own wall on purpose.
- `drops`: I read the list's tallest entries only, not all 1295, and opened no crop for them. By their places they are the watchtower, tunnel sides, and hilltops and terrain ends behind the cliffs.
- B-13, A-14, B-14 and C-14: the shape on the game map is its compass. Ours stands top left.
