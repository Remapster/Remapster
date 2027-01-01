# Review r0, Escha - Zi'Tah (288/0), run for ticket #1733

Both halves of the remark `ticket-2026-12-31` are followed. Qufim Island has its thin slanted leader, so F005 is fixed. The whole edge moved in, mostly by 5 to 10 px, to the foot of the bank. I raised nothing new.

I compared the new edge with the height map in F-5, H-11, I-11, K-9 to L-10 and J-12 to K-13: the line follows the steep step there. I also measured the drawn floor against `reachable.geojson` by script, for the whole map. About 12 % of the drawn floor is now outside it; the ticket speaks of a quarter before. What is left is narrow, or a small bay, such as those that hold a marker. Of the reached floor, less than 1 % is not drawn, nearly all of it at the ponds.

## Routes

The map has no zone line. I started at the north end and followed every way.

- North end to the west loop: F-4, F-5, F-6, E-7, D-7, E-8. Open.
- North glade by the hollow tree to the middle glade: F-6, F-7, F-8. Narrow, open; about 3 px of floor or more is drawn on each side of pond-40.
- West pond to the southwest glade and its tunnel: E-8, E-9, F-10. Open; the leader of Qufim Island now ends at the teleport and keeps clear of the tunnel, so F005 is fixed; the tunnel's closed end is meant (handoff `tunnel-southwest`).
- Middle glade by the north pond to the northeast glade and its tunnel: F-8, G-8, H-8, H-7. Open; closed end meant (handoff `tunnel-north`).
- Middle glade by the narrow way to the central crossing: F-9, G-9. Open; about 3 px of floor is drawn on each side of pond-41.
- Northeast glade to the central crossing and the east pond: H-8, H-9, I-9, I-10. Open.
- Central crossing by the south pond to the south glade and its west end: G-9, G-10, G-11, F-11, E-11. Open.
- South glade to the east, by the narrow way and by the south way: G-11, H-11, I-11, I-10. Both open; the narrow way shows floor beside pond-42 and on both sides of the crowns over it.
- East pond round the island to the east clearing: I-10, J-9, J-10, K-10, L-10. Open.
- East glade to the southeast glade and its dead end: J-10, K-11, K-12, J-13, J-12. Open past the trunks.

The trees, crystals and tunnels are as in the last run, and match the game map.

## What I am unsure of, for the editors

- **Crowns over the narrow way in H-11 and I-11.** The way is narrower since the edge moved in, and the crowns of tree-15, tree-16 and tree-17 each hide a piece of it, tree-15 right at its west mouth. Floor shows on both sides of each, and the game map has the same trees there, so I raised nothing. If it reads as shut to you, smaller trees would help.
- **The three small ponds** (pond-40 in F-8, pond-41 in G-9, pond-42 in H-11). Each sits in the middle of a narrow way. The floor beside them is drawn wider than in the data in places, so that the way reads open. Whether people walk round the water or wade through it would have to be tried in the game.
- **Three markers on the bank.** By the cartographer's handoff `markers-on-bank`, eschan_portal_1 at (715, 1204) and the pops at (1295, 1600) and (1418, 1475) stand at or just past the foot of the bank. The floor has a small bay at each. Are these places exact?
- **The drops.** `finish` lists 801 drops without a line beside walked floor, 56 of them with a line just off. I did not check them one by one. In the height maps I looked at, they are roots, crystals and the slopes of the bank.
- **The edge of the game map's floor colour** reaches about 5 to 10 px farther out than ours now. That follows from the remark.
