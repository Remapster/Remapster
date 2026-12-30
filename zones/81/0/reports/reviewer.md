# Review r0 of 81/0, East Ronfaure [S]

All 43 drawn cells were looked at. The three remarks that changed are followed. One new finding, low, for the decorator: the crowns of tree-30, tree-9 and tree-12 cover a part of a road. F004 (square wall ends) is fixed.

## Unsure

- **Trees that stay (tree-30, tree-9, tree-12).** The remark trees-off-the-roads lets all other trees stay as they are, but L-07, an editor's rule of the same day, wants no crown on a road. I raised it as low. An editor may say which one counts.
- **Place of the banner.** Nearer places to the gate are free, but they lie south of the area that banner-san-doria names. I took the remark's area as what counts.
- **Cheval River.** The name stands about 330 px east of the river, far from where the game map prints it. The decorator says its place was given in `water-names.json`, which is not in this folder. I raised nothing.
- **Closed valley in the west (G-9, F-9).** The data counts the valley behind the palisade as reached, but nobody found a way past. It stays closed, with pale lines behind.

## Routes

- Southern San d'Oria [S] to Jugner Forest [S], by G-6, G-7, H-7, I-7, I-8, I-9, I-10, J-10, J-11, K-11: open all the way, over the footbridges and through the gatehouse. Raised: the crowns on road-2 and road-6.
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
