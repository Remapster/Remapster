# Review r0 of 83/0, Vunkerl Inlet [S]

All 66 cells were looked at. One medium finding (three trees in ramps) and four low ones.

## Unsure

- **One-way drops.** Those at (817,698), (579,1519) and (1140,1433) are judged from the height map, the 3D view and, for the third, the walkable floor. None was tried in the game. The third means that people who come from Rolanberry Fields [S] cannot get up into the rest of the zone.
- **Names of the springs and the lake.** N-08 wants no leader for them, but they stand where the given positions put them, far from their water, and the game map has leaders too. Not raised.
- **Lake Jaroia's colour.** The game map paints it green like the springs; S-03 gives lakes the colour of the sea. Not raised.
- **Coast nobody reaches.** The lighthouse islet and the large islet have full lines (S-04), though S-02 and F-03 pale what nobody reaches. Not raised.
- **Hilltops.** The data counts them as floor. The game map draws none, so leaving them out looks right.

## Tools

- `lint`: the 35 loose ends are the ramps' ends, the bridge at the lake, the coast where the data ends and the closed tunnel. None is a fault.
- `drops`: the tallest beside walked floor (41 yalms at (960,960)) is an edge of the terrain on the hilltops. The next ones that I placed are the shores of the lake and the springs and the palisade.
- `leaders`: the three it flags end in water, as they should.
- `reach`: the two places cut off are behind the closed gate of the eastern fort, as its handoff says.
