# Review r1 of 83/0, Vunkerl Inlet [S]

All 61 cells were looked at. Four findings are fixed, one is accepted, none is new.

## Unsure

- **Fewer trees than the game map.** The south bank (H-8) and the hollow at E-10 have none now, though the game map draws some there. A tree of this size does not fit there without lying on a line. An editor may prefer trees that overlap, or a smaller stencil.
- **One-way drops.** Those at (817,698), (579,1519) and (1140,1433) are judged from the height map and the 3D view, and the third from the walkable floor too. None was tried in the game. The third means that people who come from Rolanberry Fields [S] cannot get up into the rest of the zone.
- **Names of the springs and the lake.** N-08 wants no leader for them, but they stand where the given positions put them, far from their water, and the game map has leaders too. Not raised.
- **Lake Jaroia's colour.** The game map paints it green like the springs; S-03 gives lakes the colour of the sea. Not raised.
- **Coast nobody reaches.** The lighthouse islet and the large islet have full lines (S-04), though S-02 and F-03 pale what nobody reaches. Not raised.

## Tools

- `leaders` says Lake Jaroia's leader crosses tree-16 and tree-30. It counts their boxes; the line passes between the trees.
- `lint`, `drops` and `reach` list the same kinds of spots as in r0, none a fault.
