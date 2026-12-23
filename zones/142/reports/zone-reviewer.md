# Zone review r0, 142 Yughott Grotto

Looked at: 142/1 and 142/2, whole and close, beside the game map, the walkable floor and the heights.

What fits: no passage joins the two maps (`passages.json` has none, and I see none in the floor). Where they overlap in `zone.webp`, map 1 lies at up to about 28 yalms and map 2 at about 40. The exits to Fort Ghelsba and Horlais Peak are spelled alike and open.

Raised: map 1 leaves out rocks that map 2 draws (medium, cartographer), and their fill (low, decorator).

Unsure:

- **Rocks.** The game map draws these rocks on neither map. I went by the ledge rule, so map 1 is the one to change. If the editors want the game map's simpler look, map 2 should lose its four rocks instead.
- **Second pool.** The great cave of map 1 has a pool in the data at 1258,902 to 1299,925, about 228 square yalms, with the same ground as the pool that is drawn in the pool cave. The game map shows only the drawn one, and the style guide draws water where the game map shows it, so this is no finding. A player will still meet a pool the map does not have. This is for the editors.
- **Arrow gaps.** On map 2 the arrows start 24 to 40 px past the end of the drawn road, on map 1 about 8 to 14 px. Two of the three on map 2 are said to keep clear of a zone marker. I cannot see the markers here, so I did not raise it.
