# Review r0, Escha - Zi'Tah (288/0), run for ticket #1410

The remark `hollows-with-water` is followed: wall-32 to wall-39 have no pit mark, all eight halves have the pond colour up to their line, and the root across each pair is still floor. No brown fill is left on the map. I raised one low finding, on the name Qufim Island.

## Routes

The map has no zone line. I started at the north end and followed every way.

- North end to the west loop: F-4, F-5, F-6, E-7, D-7, E-8. Open.
- North glade by the hollow tree to the middle glade: F-6, F-7, F-8. Narrow, open; pond-40 leaves about 2 px of floor on its east side.
- West pond to the southwest glade and its tunnel: E-8, E-9, F-10. Open; raised the name Qufim Island there, which reads as the tunnel's goal; the tunnel's closed end is meant (handoff `tunnel-southwest`).
- Middle glade by the north pond to the northeast glade and its tunnel: F-8, G-8, H-8, H-7. Open; closed end meant (handoff `tunnel-north`).
- Middle glade by the narrow way to the central crossing: F-9, G-9. Open; pond-41 leaves about 2 px of floor on its south side.
- Northeast glade to the central crossing and the east pond: H-8, H-9, I-9, I-10. Open.
- Central crossing by the south pond to the south glade and its west end: G-9, G-10, G-11, F-11, E-11. Open.
- South glade to the east, by the narrow way and by the south way: G-11, H-11, I-11, I-10. Both open; in the narrow way pond-42 leaves about 2 px of floor on its south side.
- East pond round the island to the east clearing: I-10, J-9, J-10, K-10, L-10. Open.
- East glade to the southeast glade and its dead end: J-10, K-11, K-12, J-13, J-12. Open past the trunks.

The trees, crystals and tunnels are as in the last run, and match the game map.

## What I am unsure of, for the editors

- **The three small ponds** (pond-40 in F-8, pond-41 in G-9, pond-42 in H-11). The remark does not name them; they come from the brief's table and W-12. Each sits in the middle of a narrow way. The map shows about 2 px of floor beside it, so the way reads open, but only just. In the height map and in 3D (I looked at G-9) the dark basin takes most of the way's bottom, so people may wade through rather than walk round. `stops.geojson` points the same way: it has unseen walls round all four large ponds and none at these three. Someone would have to try it in the game.
- **Old positions of the pond edges.** This folder has no earlier drawing, so I checked them against the texture map and the places the remark gives, not against the last version line by line.
- **The drops.** `finish` lists 877 drops with no line beside walked floor. I did not check them one by one. The cartographer's handoff `wall-on-bank` explains them as slope, roots and crystals. `stops.geojson` has no drop: its 30 lines are unseen walls, all along the edges of the four large ponds but one of about 1 px in F-5.
- **Which trunks have crystals**, and the crowns over narrow ways in H-11, I-10 and J-9: unchanged since the last run, and accepted there.
