# Review r0 of 104/0, Jugner Forest

The four changed remarks are followed. Two new findings, both medium and both for the decorator: the leaders of Abyssea - Vunkerl (J-8) and Jugner Forest [S] (G-11).

## Routes

- La Theine Plateau to Batallia Downs, by E-11, F-10, F-8, G-7, H-8, I-8, J-7, J-5, K-5, L-5: the trail can be followed all the way, and no pine stands on it.
- Trail to Carpenters' Landing (west), by F-7, F-6, E-6: clear, the cave mouth is open.
- Trail to Carpenters' Landing (east), by J-8: the tunnel is right, but the leader of Abyssea - Vunkerl lies across its mouth. Raised.
- Trail to Davoi, by H-9, H-10, G-10, G-11, G-12: open, but the leader of Jugner Forest [S] lies across it at G-11. Raised.
- King Ranperre's Tomb to the lake, by F-5, G-5: ends at the rocks at G-6. The walkable data is closed there too, and the rocks show why.
- Trail to Spore Hollow, by J-7, K-7, K-6: clear, round the east end of the ridge.
- Spore Hollow to the crystal ridge, by L-7: closed by the chain, which hides ledge-6 now. The strip behind it is pale.
- Trail past the raised grounds, by F-8, F-9, E-10, G-9, H-9, H-10: all four are closed and bare inside, so they read as high ground nobody gets onto. The low side can be walked everywhere.
- Outpost to the pond at J-9 and its crystal chain: clear, the chain can be passed at its north-east end.
- Outpost to Tisaret River, by I-9, J-10, J-11, J-12: clear. ledge-300 is passed by the crossing at (1265,1452).
- Outpost to Vadout Brook, by H-9, H-10, H-11, H-12: clear. The dead-end tunnel is closed.
- Batallia Downs to L-6, by K-5, K-6: clear, a dead end.

## What I am unsure of

- Both leaders belong to names that exits.json places, not labels.json. I take them as the decorator's to move; if they are not, the findings are for compose. My review of 2026-12-30 did not mention them, and I cannot tell whether they were on the map then.
- The leader way I offer for Abyssea - Vunkerl still passes 10 px in front of the tunnel's mouth. I found no place for the name that avoids this altogether.
- Behind ledge-300 (J-11) the data has the ground as out of reach, while the texture shows a bank of rock over the river at (1265,1452). It stays floor, as southeast-bank-ledge asks. Only a try in the game settles it.
- The trail's banks (ledge-302 to ledge-321) are not on the game map. W-05 asks for them; an editor may prefer the trail without them.
- The tip of the pine on the lake's island meets the shore line. pine-stencil fixes its foot and width, so I raised nothing.

## Checks

- Pines: 56, 28 of each stencil, 22 to 26 px wide. A script found none on a wall, a ledge, the trail or another pine; the closest, at I-8 and J-6, I looked at at zoom 8. I had no older drawing to compare their feet with.
- Reach: five of six exits are joined. King Ranperre's Tomb is closed off by the rocks (tomb-valley-rocks). The four islands are meant by handoffs.
- Lint: 45 loose ends, all at the trail's banks, the rock steps or the crystal chain. Three floor slivers under 3 px2, not visible.
- Doors: none. Labels: the 12 in labels.json are clear.
- Leaders: the two that end on water name that water. The Outpost's stops 11 px short of the house, as on the game map.
- Drops: I compared barriers.geojson with the drawn lines by script. What is left lies past the exits or at trees, posts, ponds and the map's edge.
