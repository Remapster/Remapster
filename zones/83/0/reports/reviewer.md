# Review r0 of 83/0, Vunkerl Inlet [S] (regeneration ticket)

All 66 cells were looked at. The four changed remarks are followed. Two low findings are new, both for the decorator: the lighthouse's foot lies on the shore line (L-5), and the west exit's arrow starts 9 px beside its road (D-7).

## The changed remarks

- **west-gate-ledge** (E-7): ledge-152 runs from the west wall to (649,913), ledge-106 is kept. The ramp from x 650 to 662 is open; the height map shows an even slope there (about 32 up to 40 yalms). The gate is open.
- **memjar-north-ledge** (F-12): ledge-tb0479 runs from wall to wall by the points of the remark, with no gap.
- **memjar-drop-arrow** (F-12): one red arrow at (812,1519), 56 x 20, pointing south, clear of the spring and the trees.
- **stream-ends** (E-6, E-9): both streams go on round the bend by the points of the remark. Their ends are open and fade out.

## Routes

- Jugner Forest [S] in the north to Ludiwa Spring and the tower: F-4, E-5, F-5, G-5. Gate and ramps open. Clear.
- From there east over the bridge to the south shelf: G-5, H-5, H-6, H-7, I-7. Ramp in H-5 and the bridge open. Clear.
- On to the eastern fort: I-6, J-6, K-6. Tunnel dashed with open mouths; the palisade in the north is closed and what lies behind it is pale, as closed-east-gate says.
- South over the second bridge to Lake Jaroia: I-7, I-8, H-8, G-8, G-9, and by I-9, H-9, H-10. Ramps in I-8, G-8 and H-10 open. Clear.
- Ludiwa side to the west gate: from F-6 over the bridge in F-7 to E-7, on to Jugner Forest [S]. The ledge at (817,700) is a drop to the east only and has its red arrow. The west exit's arrow is out of line: raised.
- West gate to Lake Jaroia: E-7, E-8, F-8, F-9, G-9. Ramp and bridge open. Clear.
- Lake Jaroia to the south-west fort and Jugner Forest [S]: F-10, F-11, E-11, D-11, D-10. Ramps and gate open. Clear.
- South-west fort to Memjar Spring: by F-11 and F-12, open both ways. By the tunnel in E-12 and F-13 the way north ends at a drop with its arrow.
- Lake Jaroia to Memjar Spring by the tunnel in F-11: the ledge in F-12 now reads as a drop to the south only.
- Memjar Spring to Rolanberry Fields [S]: G-12, H-11, I-11, J-12. The ledge in I-11 is a drop into the basin and has its arrow.
- Dead ends in G-4, H-4, G-6, J-7, I-9, D-12 and H-13: closed at their ends. Clear.

## Unsure

- **Kind of tree.** Enlarged, the tree marks of the game map are narrow and pointed, closer to the conifer stencil than to the broadleaf tree we use. The 3D view shows leafy trees with a pointed crown, no firs. Not raised, as the data speaks for the broadleaf tree; an editor may decide.
- **One-way drops.** Only the one north of Memjar Spring was tried in the game. Those at (817,698), (579,1519) and (1140,1433) are judged from the heights and stops.geojson. The last means that people from Rolanberry Fields [S] cannot get up into the rest of the zone, while the surveyor's rolanberry-basin speaks of a way up. The two lines I measured across it drop 6 to 7 yalms within 4 to 6 yalms. A try in the game would settle it.
- **Fewer trees than the game map**, in H-8 and E-10 above all: accepted earlier (F005), not raised.
- **Names of the springs and the lake.** They have leaders though N-08 wants none, as they stand far from their water and the game map has leaders too. Not raised.
- **Lake Jaroia's colour.** Green on the game map, the sea's colour here by S-03. Not raised.
- **Coast nobody reaches.** The lighthouse islet and the large islets have full lines (S-04), though S-02 and F-03 pale what nobody reaches. Not raised.

## Tools

- `leaders` says Lake Jaroia's leader crosses tree-16 and tree-30. It counts their boxes; the line passes between the trees.
- `leaders` says three leaders end on no floor: they end in the water they name, as they should.
- `lint` lists the open ends of ramps, stream and coast ends and the lake bridge, none a fault. The `drops` it lists are small, on the banks; the five tallest, looked at one by one, are cliff sides outside the drawn floor.
- `reach` and `doors` are OK.
