# Review r0 of 83/0, Vunkerl Inlet [S] (regeneration ticket)

All 66 cells were looked at. What the ticket asks for is on the map. F006 and F007 are fixed. One low finding is new, for the decorator: the head of tower-nashrons-fist lies over the island's water edge (G-10).

## The ticket (ticket-2026-12-31)

- **Gates** _2b0 (F-4), _2b1 (I-6), _2b2 (E-7), _2b3 (D-11): each has two lines 1.5 px thick and 2.5 px apart, as R-03 has it for ways under 12 px, in rm-f-ink, from palisade end to palisade end, plain, with floor between. The one in E-7 is turned with its palisade. The 3D view shows the same shut wooden grille at all four.
- **F006**, the lighthouse (L-5): clear of the shore, at 90 % size. On the left the gap to the shore is only about 1 px.
- **F007**, the west exit's arrow (D-7): at y 911, in line with the tunnel's end.

## Routes

- Jugner Forest [S] in the north to Ludiwa Spring and the tower: F-4, E-5, F-5, G-5. The gate reads as shut, the ramps are open. Clear.
- From there east over the bridge to the south shelf: G-5, H-5, H-6, H-7, I-7. Ramp in H-5 and the bridge open. Clear.
- On to the eastern fort: I-6, J-6, K-6. The gate reads as shut. Tunnel dashed with open mouths; the palisade in the north is closed and what lies behind it is pale, as closed-east-gate says.
- South over the second bridge to Lake Jaroia: I-7, I-8, H-8, G-8, G-9, and by I-9, H-9, H-10. Ramps in I-8, G-8 and H-10 open. Clear.
- Ludiwa side to the west gate: from F-6 over the bridge in F-7 to E-7, on to Jugner Forest [S]. The ledge at (817,700) is a drop to the east only and has its red arrow. The west exit's arrow is now in line.
- West gate to Lake Jaroia: E-7, E-8, F-8, F-9, G-9. Ramp and bridge open. Clear.
- Lake Jaroia to the south-west fort and Jugner Forest [S]: F-10, F-11, E-11, D-11, D-10. Ramps open, the gate reads as shut. Clear.
- South-west fort to Memjar Spring: by F-11 and F-12, open both ways. By the tunnel in E-12 and F-13 the way north ends at a drop with its arrow.
- Lake Jaroia to Memjar Spring by the tunnel in F-11: the ledge in F-12 now reads as a drop to the south only.
- Memjar Spring to Rolanberry Fields [S]: G-12, H-11, I-11, J-12. The ledge in I-11 is a drop into the basin and has its arrow.
- Dead ends in G-4, H-4, G-6, J-7, I-9, D-12 and H-13: closed at their ends. Clear.

## Unsure

- **Gates from afar.** At normal size the two lines and the palisade ends look like a small box. This is the measure R-03 gives for a narrow way, so it is not raised.
- **How the gates open.** That a player opens them by examining them, without a key, comes from the ticket. I could not check it in this folder.
- **The palisade north of the eastern fort** (K-5) also has a shut gate. The data has no door there and nobody gets through, so it stays one wall line (E-01).
- **Kind of tree** (from the review of 2026-12-30, not looked at again). Enlarged, the tree marks of the game map are narrow and pointed, closer to the conifer stencil than to the broadleaf tree we use. The 3D view shows leafy trees with a pointed crown, no firs. Not raised, as the data speaks for the broadleaf tree; an editor may decide.
- **One-way drops.** Only the one north of Memjar Spring was tried in the game. Those at (817,698), (579,1519) and (1140,1433) are judged from the heights and stops.geojson. The last means that people from Rolanberry Fields [S] cannot get up into the rest of the zone, while the surveyor's rolanberry-basin speaks of a way up. In the review of 2026-12-30, two lines measured across it dropped 6 to 7 yalms within 4 to 6 yalms. A try in the game would settle it.
- **Fewer trees than the game map**, in H-8 and E-10 above all: accepted earlier (F005), not raised.
- **Names of the springs and the lake.** They have leaders though N-08 wants none, as they stand far from their water and the game map has leaders too. Not raised.
- **Lake Jaroia's colour.** Green on the game map, the sea's colour here by S-03. Not raised.
- **Coast nobody reaches.** The lighthouse islet and the large islets have full lines (S-04), though S-02 and F-03 pale what nobody reaches. Not raised.

## Tools

- `leaders` says Lake Jaroia's leader crosses tree-16 and tree-30. It counts their boxes; the line passes between the trees.
- `leaders` says three leaders end on no floor: they end in the water they name, as they should.
- `lint` lists the open ends of ramps, stream and coast ends and the lake bridge, none a fault. The `drops` it lists are small, on the banks; the walls and floor have not changed since the review of 2026-12-30, which looked at the five tallest one by one: cliff sides outside the drawn floor. Not looked at again.
- `reach` and `doors` are OK. `reach` lists the four gates as things that cover a narrow way: that is their purpose.
