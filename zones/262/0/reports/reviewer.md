# Review r0 of map 262/0, Foret de Hennetiel (regeneration ticket, 2026-12-31)

The map has what was asked for. No new finding; F005 is fixed. Nothing is open.

- **palm-bridges (cartographer): followed.** All ten trunks are there, two at each crossing: H-7, G-6, G-9/G-10, I-10, E-8. I looked at each at zoom 12: the floor runs into the landing at both ends, no gap and no line parts it, and the shore beside and between the trunks is still there.
- **palm-crowns (decorator): followed.** Each trunk has its crown at the far end, five fronds on each side. No frond lies on the way or on a landing. Names, arrows and the boat band are clear of them.
- **palm-bridges (reviewer): followed.** I raised nothing about the bridges having no floor in the data.
- **F005: fixed.** The palm in E-10 stands clear of wall-12, with a gap of only about 1.5 px.
- **Earlier remarks still hold.** The five river ends are open and fade, the boat band is unchanged in its course, and all woods are of tree-adoulin.

## What I am unsure of

- **Two crown sides are shorter** than the remark's 10 px, to keep off the grid lines: the south side of the northern crown in G-9 and, slightly, the west side of the western crown in E-8. The remark asks for all ten alike, and also for no contact with the grid. I took the second as the stronger wish.
- **The shore over the bridge lines (G-9/G-10, I-10).** At the east ends the lighter shore lies over the ends of the bridges' side lines, at the other crossings under them. It shows as darker dots of about 2 px at zoom 12 and not at normal size, so I did not raise it.
- **The palm in H-11.** The foot of its trunk stands about 1 px from the coast. It does not cross it.
- **The boat band beside "Sih Gates" (H-8, I-8).** Still narrow there, with a gap at the lower left of the name, as in the last review. The editors may prefer another place for the name.
- **The pit in the sand clearing.** No floor is known below it, so it is a pit. It could also be the mouth of a closed tunnel.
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
- Sand clearing, F-10 by G-10 to F-12: ends at the pit, which shows why. No bridge leads to this land, only the river.
- North lands to south lands: no bridge joins the two groups. The boat band in the river between them shows how people get over.

## What the checks list and I did not raise

- `reach`: z7a0 and the sand clearing are not joined to the rest, because rivers part them; both have a handoff. The bridges join all the others.
- `lint`: all twelve loose ends are banks or coast that the decorator carries on.
- `doors`: twenty of them are the two ends' boxes of the palms, at the bridges; the other three stand in open ways. This map has no rooms.
- `labels`: walls 43 and 60 touch only the text box of "Sih Gates", the letters are clear. "Dho Gates" of z7a6 stands on the sea, beside its arrow.
- `leaders`: Zoldeff River ends in the water it names.
- `drops`: I read only the tallest forty and the walls just off a line, not the whole list of 976. The tallest are at the tunnels and the outer end of the data; I did not check each of the others.
- `stops.geojson`: all 33 drops are marked as having a way back up. I did not go through its unseen walls one by one.
