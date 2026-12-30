# Review r0 of map 262/0, Foret de Hennetiel (regeneration ticket, 2026-12-30)

The map has what was asked for. One low finding, for the decorator: the right frond of palm.south-west lies on wall-12 (E-10).

- **Ticket (#277).** All eleven woods are of tree-adoulin, and no tree of the earlier sort is left. The trees keep clear of floor, walls, water, tunnels, arrows and names.
- **river-ends-open: followed.** All ten banks end at the points the remark gives. The two banks of each river stay apart, the water fades between them, and no line closes the end.
- **river-boat-band: followed.** The waves run from (725,895) to about (1225,1165), bow from west to east, and keep off shores, islets, arrow and name.
- **F004 (accepted by an editor).** The shore at the landings is now lighter than the walls, so the five crossings read as open.

## What I am unsure of

- **The boat band beside "Sih Gates" (H-8, I-8).** The remark's line runs through the name there, and also asks to keep clear of it. The band goes round the headland instead, only about 16 px wide, not 40, with a gap of two waves at the lower left corner of the name. It still reads as one band. The editors may prefer another place for the name.
- **The arrow of z7a2.** It points up the river past the headland, not straight at its name. Accepted as before: the land there is too narrow for the name.
- **The five crossings.** That people wade across at doors _7a0 to _7aj comes from the roles' notes. The walkable data has no floor in the river there.
- **The pit in the sand clearing.** No floor is known below it, so it is a pit. It could also be the mouth of a closed tunnel.
- **The green land between the paths.** The data counts it as walkable, the map leaves it as paper, as the game map does. Nobody has proved that no way leads up.
- **Zoldeff River.** Its name stands far from the river with a leader, as on the game map and at the given place. Accepted.

## Routes

Walked on the picture alone, at zoom 2.

- z7a4 (E-6) by E-7, D-7 and E-8 to the crossing _7a0/_7a1, then E-9: clear, the crossing reads as open.
- z7a6 (D-10) by E-10, E-9 and F-9 to the crossing _7a6/_7a7 (G-9, G-10): clear. Raised the palm beside the path.
- From E-9 by F-8 to the landing in G-7, and by F-10 to the river landing: clear.
- Beach D-11 by E-10 to the main path: clear.
- z7a2 (H-9) by H-10 to the crossing _7a8/_7a9 (I-10), and to the beaches H-11 and I-11: clear.
- z7a0 (I-6) by J-7 and J-8 to the landing J-9, and by I-7 to the crossing _7a4/_7a5 (H-7): clear.
- H-7 by H-6 and G-6 to the crossing _7a2/_7a3, then F-6 to the clearing F-5: clear.
- South-east land, I-10 by J-10 to the landings J-9, the dead end K-10 and the beach J-11: clear.
- Sand clearing, F-10 by G-10 to F-12: ends at the pit, which shows why.
- Boat band F-7 to J-9: reads as one band, see above.

## What the checks list and I did not raise

- `reach`: three exits and four lands are not joined, because rivers part them.
- `lint`: all twelve loose ends are banks or coast that the decorator carries on.
- `doors`: the doors stand in the rivers or on open ground; this map has no rooms.
- `labels`: walls 43 and 60 touch only the text box of "Sih Gates", the letters are clear. "Dho Gates" of z7a6 stands on the sea off the west coast, beside its arrow.
- `leaders`: Zoldeff River ends in the water it names.
- `drops`: I did not go through the whole list. The tallest are at the tunnels and the outer end of the data; most others are banks inside the land left as paper.
