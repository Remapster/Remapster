# Review r0 of map 262/0, Foret de Hennetiel (regeneration ticket #1408, 2026-12-31)

The map has what was asked for. No new finding, and nothing is open.

- **hollows-with-water (cartographer): followed.** I looked at the hollow at (828,1485) in F-12 at zoom 14. wall-101 has no pit mark any more and keeps its place and size. The pond colour fills it up to the line, and there is no brown and no floor inside. Both handoffs say so and take back the dry pit.
- **Earlier remarks still hold.** The ten palm bridges are open at both ends and have their crowns, the boat band is there, and the five river ends are open and fade.

## What I am unsure of

- **The small puddles in the paths.** The brief's table "Hollows with water" also lists many small ones, 2 to 18 square yalms, and W-12 asks for a pond at each hollow of that table. The cartographer left them as plain floor (handoff puddles-are-floor), and I agree. In the 3D view the one at (1004,1130) is a flat patch with reeds, level with the path, and the one at (799,793) a shallow strip about a step lower. The hollow in F-12 is a real drop. The game map draws none of the puddles, and Bev's remark names only F-12. I saw (1100,1290) and (1036,1374) in the texture only, where they look the same, and did not check the others one by one. If the editors want them as ponds, that is for them to say.
- **Two crown sides are shorter** than the 10 px of the remark palm-crowns, to keep off the grid lines (G-9, E-8). Accepted in the last review, unchanged.
- **The palm in H-11.** The foot of its trunk stands about 1 px from the coast. It does not cross it.
- **The boat band beside "Sih Gates" (H-8, I-8)** is narrow there, with a gap at the lower left of the name. The editors may prefer another place for the name.
- **The tunnel of z7a2 (H-9).** Its south side touches the wall of the dead end beside it. The two lie that close in the data, and the mouth is open, so I did not raise it.
- **The green land between the paths.** The data counts it as walkable, the map leaves it as paper, as the game map does. Nobody has proved that no way leads up.

## Routes

Walked on the picture alone, at zoom 2.

- z7a4 (E-6) by E-7, D-7 and E-8 over the palm bridges to E-9: clear, reads as a way across.
- z7a6 (D-10) by E-10, E-9 and F-9 over the palm bridges (G-9, G-10) to H-10: clear.
- From E-9 by F-8 to the landing in G-7, and by F-10 to the river landing: clear.
- Beach D-11 by E-10 to the main path: clear.
- z7a2 (H-9) by H-10 over the palm bridges (I-10) to J-10, and to the beaches H-11 and I-11: clear.
- z7a0 (I-6) by J-7 and J-8 to the landing J-9, and by I-7 over the palm bridges (H-7) to H-6: clear.
- H-7 by H-6 over the palm bridges (G-6) to F-6 and the clearing F-5: clear.
- South-east land, I-10 by J-10 to the landings J-9, the dead end K-10 and the beach J-11: clear.
- Sand clearing, F-10 by G-10 to F-12: ends at the pond, which shows why. No bridge leads to this land, only the river.
- North lands to south lands: no bridge joins the two groups. The boat band in the river between them shows how people get over.

## What the checks list and I did not raise

- `reach`: z7a0 and the sand clearing are not joined to the rest, because rivers part them; both have a handoff. The bridges join all the others.
- `lint`: all twelve loose ends are banks or coast that the decorator carries on.
- `doors`: twenty of them are the boxes of the palms, at the bridges; the other three stand in open ways. This map has no rooms.
- `labels`: walls 43 and 60 touch only the text box of "Sih Gates", the letters are clear. "Dho Gates" of z7a6 stands on the sea, beside its arrow.
- `leaders`: Zoldeff River ends in the water it names.
- `stops.geojson`: I tested all 149 lines against the drawn floor by script. The only unseen walls that run over it, more than 2.5 px from a drawn line, are at the ten palm bridges, where the trunks lie. No drop lies on it.
- `drops`: I read only the tallest forty of 976, not the whole list. Those I placed are at the tunnels, at the outer end of the data, or on banks beside the paths.
