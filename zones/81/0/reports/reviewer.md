# Review r0 of 81/0, East Ronfaure [S]

All 43 drawn cells were looked at, and E-5 and E-6 for the city wall. The remark ticket-2026-12-31 is followed: the outer line of the city wall runs north beside the inner one to y 572. F005 (tree crowns on roads) is fixed. No new finding.

## Unsure

- **City wall, west side.** The game map has one line north of the west corner, and the data has none there. The second line rests on the ticket alone. I could not compare it with East Ronfaure (101/0), as that map is not in this folder.
- **City wall, east side.** From y 626, where the cliff meets wall-3, to y 572 only the inner line goes on, as on the game map. The ticket does not name this piece, so I raised nothing. An editor may want the second line there too.
- **tree-18 (H-7).** The top of its crown touches the edge of road-1 by about 0.1 square px. The road reads whole, so it is no finding.
- **Cheval River.** The name stands about 270 px east of the river, far from where the game map prints it. The decorator says its place was given in `water-names.json`, which is not in this folder. I raised nothing.
- **Closed valley in the west (G-9, F-9).** The data counts the valley behind the palisade as reached, but nobody found a way past. It stays closed, with pale lines behind.

## Routes

- Southern San d'Oria [S] to Jugner Forest [S], by G-6, G-7, H-7, I-7, I-8, I-9, I-10, J-10, J-11, K-11: open all the way, over the footbridges and through the gatehouse. The crowns on road-2 and road-6 are gone (F005).
- Gate to the north-east valley, by G-6, H-5, I-5, J-5, K-5, K-4: open; the valley is a dead end, closed as on the game map.
- Field to the basin in the east, by J-7, K-7, K-8, L-8: open; dashed tunnel with both mouths free.
- Footbridge in I-9 to the ruins in the south, by H-9, H-10, H-11, G-11: open up to the long wall; the land behind it is pale and meant so (south-land).
- Footbridge in I-9 to the palisade, by H-9, G-9: ends at the palisade, meant (west-valley).
- Gate to the west side, by G-6, G-7, F-7: ends at the city wall, whose gate is closed (west-gate-closed).

## Flagged by the tools, and fine

- `doors`: _290 and _291 stand in ways that are open on the map.
- `reach`: the three islands are the south land, its yard and the west valley, all meant.
- `leaders`: the river's dot lies in the middle of the water, which is only 8 px wide there; its leader crosses the cliff once and a road band that has no lines.
- `lint`: the loose ends are free-standing ruin walls.
- `drops`: the tallest are the gatehouse and short ruin pieces of under about 20 px, which are left out (ruin-walls).
