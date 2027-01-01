# Review r0 of map 262/0, Foret de Hennetiel (regeneration ticket #1737, 2027-01-01)

The map has what was asked for. No new finding, and nothing is open.

- **ticket-2026-12-31 and teleport-name (decorator): followed.** H-11 has no name at the teleport, (1037,1369). The brief's table of exits marks it "people only arrive here", Akaden's word in teleport-name says the same, and N-02 gives places of arrival no name. The decorator's handoff teleport-arrival-h11 says why.
- **What changed in this run.** `drawing.svg`, `decor.svg` and `labels.json` are the same files as in the last review (same hashes). Only `map.svg` was made again. I looked at all 57 cells in it and saw nothing lost: the ten palm bridges with their crowns, the boat band, the pond in F-12 and the five open river ends are there.

## What I am unsure of

- **The teleport in H-11.** That people only arrive there rests on the exits table and on Akaden's word. `features.geojson` has only a marker with the zone, set by hand, and no direction. No picture shows it either way.
- **The small puddles in the paths.** The brief's table "Hollows with water" also lists many small ones, 2 to 18 square yalms, and W-12 asks for a pond at each hollow of that table. The cartographer left them as plain floor (handoff puddles-are-floor), and I agree. In the last review the 3D view showed the one at (1004,1130) as a flat patch with reeds, level with the path, and the one at (799,793) as a shallow strip about a step lower. The hollow in F-12 is a real drop. The game map draws none of the puddles, and Bev's remark names only F-12. (1100,1290) and (1036,1374) were seen in the texture only, where they look the same; the others were not checked one by one. I did not look at them again. If the editors want them as ponds, that is for them to say.
- **Two crown sides are shorter** than the 10 px of the remark palm-crowns, to keep off the grid lines (G-9, E-8). Accepted in the last review, unchanged.
- **The palm in H-11.** The foot of its trunk stands about 1 px from the coast. It does not cross it.
- **The boat band beside "Sih Gates" (H-8, I-8)** is narrow there, with a gap at the lower left of the name. The editors may prefer another place for the name.
- **The tunnel of z7a2 (H-9).** Its south side touches the wall of the dead end beside it. The two lie that close in the data, and the mouth is open, so I did not raise it.
- **The green land between the paths.** The data counts it as walkable, the map leaves it as paper, as the game map does. Nobody has proved that no way leads up.

## Routes

Walked again on the new picture alone, at zoom 2. No route changed.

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
- `stops.geojson`: Not run again, as the drawing is the same. The last review tested all 149 lines against the drawn floor by script. The only unseen walls that run over it, more than 2.5 px from a drawn line, are at the ten palm bridges, where the trunks lie. No drop lies on it.
- `drops`: 976 are listed. I read only the tallest 26 this time, the last review the tallest forty; nobody read the whole list. Those I placed are at the tunnels, at the outer end of the data, or on banks beside the paths.
