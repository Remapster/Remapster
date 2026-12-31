# Report, decorator, 104/0, round r0

No findings or feedback were open.

- **Water:** Lake Mechieume, the rivers and their two springs, and the two ponds, each with a thin edge.
- **Trail:** follows the path in the texture, with its side branch in the east. The game map draws the same course.
- **Crossings:** 12 fallen logs over the river, from the texture. The earlier run's F003 asked for such a sign.
- **Landmarks:** the outpost house and its watchtower, the great conifer on the island, the mushrooms of Spore Hollow, the crystal ridges, the rocks that close the valley of King Ranperre's Tomb and the north shore, the posts on the way to Davoi.
- **Hills and trees:** stencils where the game map has them, fewer as they are larger. Very narrow hills have none.
- **Labels:** six exits, Lake Mechieume, Maiden's Spring, Vadout Brook, Tisaret River, Outpost, Spore Hollow.

## Unsure

- Lake Mechieume: the print on the game map is too coarse to tell c from e. The spelling is that of the area name in decor.svg.
- Carpenters' Landing: spelled as on the game map, not as in exits.json.
- The mushrooms and the watchtower are not on the game map. They can go if the map should stay plainer.
- The arrow to the eastern Carpenters' Landing does not run on in the direction of its tunnel.

## Round r1

No findings or feedback for the decorator. The drawing changed in three places:

- The ways past to La Theine Plateau and Batallia Downs are shorter. Both arrows now start at their new ends, and the labels moved in with them.
- The west terrace is on the map now. The tree beside it still stands clear of the wall, so it stays. The step the game map draws there is left out, as the cartographer's note says it can be walked over.

# Run of 2026-12-30, round r0

**Remark crystal-ridges-as-chains: done.** The four single crystals are gone. Three crystal chains stand on the points given: L-7 (1551,842) to (1488,909), K-9 to J-10 (1345,1181) to (1303,1223), J-10 (1285,1259) to (1276,1303). Over the texture all three lie along the pale ridges. The last is short, so it is a single link.

**Trees at the new ledges.** The cartographer carried several ledges on, and some trees then stood across them. Moved clear, by 4 to 17 px: tree-31 (also out of the ramp at (1012,1200)), tree-34, tree-35, tree-39 and tree-54. Trees 31, 34 and 39 are a little smaller now. tree-23 moved 3 px to make room. The four ramps are free.

Water, trail, landmarks and labels are unchanged. The label and decor checks are clear.

## Unsure

- L-7: a short piece of ledge-6 shows beside the narrow middle link of the chain, as the ledge runs about 3 px beside the ridge's middle. Both lines come from remarks, so I left them.
- The new ledges have no red arrow, as the data has nobody on their high side.
- The older points above still hold.

## Round r1 (2026-12-30)

No findings or new feedback for the decorator. The drawing has 24 new ledges, most of them the banks of the sunken trail, and the gap south of Spore Hollow is closed.

- **Trail:** it runs between the banks. Three points moved by 1 or 2 px, so that its edge keeps 2 px from every bank.
- **Trees moved** clear of the new lines: tree-5, 17, 20, 22, 23, 34, 40, 41, 50 and 51. tree-5 moved 31 px and tree-50 19 px, near two trees of the game map. tree-41 moved 32 px, north of the rock step ledge-323. tree-51 moved 30 px south.
- **Trees left out:** tree-4, tree-47 and tree-55. Between the new ledges and the walls there is no room for them.
- **No red arrows** at the new banks: people get to both sides, and the data has a way back at each drop it finds there.

The chains, water and labels are unchanged. The label and decor checks are clear.

### Unsure

- People can jump down some of these banks into the trail. If the editors want arrows there, the drops in stops.geojson give the places.

# Run of 2026-12-31, round r0

**Remark pine-stencil: done.** All 56 trees are pines now, 28 pine-1 and 28 pine-2, with their ids and `data-tree="pine"`. They are 22 to 26 px wide, 24 on average, and 28 are mirrored. Every foot is on its old px, but for the four with a new one: tree-11 (1214,819), tree-40 (903,1424), tree-41 (989,1460) and tree-island (1055,681), which is 22 px wide. No two neighbours have the same stencil facing the same way.

The outlines of all pines were measured against walls, ledges, trail, water, names, hills and each other: each keeps at least 2.5 px. I looked at every tree in the finished picture too. The one exception is tree-island, whose tip reaches the islet's shore line.

**Remark crystal-ridges-as-chains: done in the last run, unchanged.** The cartographer has since put ledge-6 under the middle of the chain at L-7.

Water, trail, landmarks and labels are unchanged. The label and decor checks are clear.

## Unsure

- tree-island: its tip lies on the north shore line of the islet. The foot and the width are the remark's.
- Lake Mechieume, Maiden's Spring and Tisaret River stay where they were, not on the middles that water-names.json suggests. There the smaller names would come away from the place where the game map starts them (N-08).
- Of the older points above, these are settled: the piece of ledge-6 beside the chain, and the ramps, which are closed now.

## Round r1 (2026-12-31)

exits.json now brings two names of its own, Abyssea - Vunkerl and Jugner Forest [S]. Both had a leader in a bad place. They are in labels.json now, with their ids, dots and links.

- **F009, fixed:** the leader of Abyssea - Vunkerl runs over the floor north of the tunnel to Carpenters' Landing. It crosses one wall and leaves the mouth open.
- **F010, fixed:** Jugner Forest [S] stands east of Vadout Brook in two lines. Its leader crosses the brook and one wall, and the way to Davoi is free.

Nothing else changed. The label check is clear for all 14 names.

### Unsure

- The tail of the J in Jugner comes within about 2 px of the end of its leader.
