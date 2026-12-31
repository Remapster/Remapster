import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"L-11":"jump line ends inside both islands, outline closed, clean","M-11":"island closed and filled to its line, clean"})
d['summary']="The new drawing by compose is sound: islands dark and closed, central land pale without floor, jump lines and keys readable, and the dark dots where pale lines met are gone. What is missing are the two names the ticket asks for: labels.json is empty, so neither Monarch Linn nor Misareaux Coast is on the map."
d['remarks']={}
common=(" What right looks like: the text exactly as in the table of exits in brief.md, which is its source for the note. No way leads off this closed island, and people get about here by being carried (E-13), so it reads as a teleport to another zone: type door, small and pale, beside the place, with no exit arrow (N-02). If your data shows a door, gate or boat there, it is an exit label instead (E-04); say so in your handoff. "
 "The handoff zone-markers-without-exit, which left the names out for want of exits and zone names, no longer holds: the brief now has both.")
d['new']=[
{"role":"decorator","cell":"E-8/b2","box":[577,964,770,1051],"ids":[],"severity":"medium","category":"missing","title":"The way to Monarch Linn has no name",
 "text":"The regeneration ticket asks for a label at the exit to Monarch Linn, px (621, 1010), and the brief lists it there. The point lies on the island inside wall-37, but labels.json is empty and the map shows nothing, so a player sees a dead end."+common+" There is free paper above and to the right of the island, between the grid lines at y 960 and 1088; keep 3 px from wall-37, and clear of the jump lines and of the pale tip of the central land from x 777 on."},
{"role":"decorator","cell":"M-9/a1","box":[1549,1071,1830,1171],"ids":[],"severity":"medium","category":"missing","title":"The way to Misareaux Coast has no name",
 "text":"The regeneration ticket asks for a label at the exit to Misareaux Coast, px (1613, 1105), and the brief lists it there. The point lies in the north-east corner of the island inside wall-28, but labels.json is empty and the map shows nothing. This is a main way into the zone, and a player cannot find it."+common+" There is free paper to the right of the island, from about x 1625, between the grid lines at y 1088 and 1216; keep clear of the jump line that leaves the south-east corner at (1614, 1164). Also in: L-9. Letter both names of this map alike."}]
d['new'][1]['text']=d['new'][1]['text'].replace("This is a main way into the zone, and a player cannot find it.","A player cannot see that a way leads out here.")
d['changes']=[{"id":"F005","status":"fixed","why":"Looked at every join named: (1497, 974), (1521, 951) and (1523, 943) in L-7 and L-8, and those in G-7, G-9, H-9, I-9 and K-10. Pale lines now meet in one even tone, with no dark dot."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, Riverne - Site #A01 (30/2)

All 44 cells looked at. The map goes back to the decorator for two missing names.

- **New, medium, decorator**: no name at the exit to Monarch Linn (E-8, px 621, 1010).
- **New, medium, decorator**: no name at the exit to Misareaux Coast (M-9, px 1613, 1105).
- **F005, fixed**: pale lines meet in one even tone; the dark dots are gone.
- **The drawing by compose**: walls, floors, open ends, jump lines and keys are right in every cell. The map has no road and no leaves over a way, so those parts of the ticket show nothing here.

## Routes

The only ways between the islands are the jump lines (E-13). None of the routes below raised anything but the two names.

- Misareaux Coast (M-9) to the small island M-10, by the jump line down the east side: readable; the start has no name, raised.
- Misareaux Coast (M-9) to the central land at L-8: readable; the far end is on pale land, which stands for the land of map 1.
- Central land (K-10) to the island K-10/L-10, on to M-11, and by the key to K-11: readable.
- Central land (J-10) to the small island J-10/J-11, and by the key to K-11, then J-11 and I-11: readable.
- Central land (G-10) to the island F-10, on to G-11: readable.
- Central land (F-8) to E-9, on to F-10: readable. Central land (G-9) to the small island F-9: readable, a dead end.
- Island F-10 by the key to D-9, on to C-8/D-8: readable. D-9 to Monarch Linn (E-8): readable; the end has no name, raised.
- Island H-10: no jump line leads to it; see below.

## Unsure

- **Lettering of the two names**: the ticket calls them exits, but both islands are closed and nothing in the data shows a door or zone line. I asked for the small pale lettering of a teleport (N-02), without an arrow. An editor may want the large exit lettering.
- **Exact places**: the ticket says exits.json has exact places now. The exits.json in this sandbox lists no exit, and the brief still calls both places "set by hand, not exact". The px are the same as in the ticket, so I used them.
- **Island H-10**: the only one of the 16 islands with no jump line. The ids of the jumps run from 2a to 2p and leave out 2h. Either nobody gets there, or a jump is missing in jumps.json, which is not in this sandbox. If nobody gets there, F-03 would make its outline pale. Not raised, as the remark central-land-unreached says the islands keep their walls.
- **Keys**: those at E-10, J-11 and K-11 lie over a corner of their island, and the one at J-11 fills about half of it. They read well, so not raised.
- **F-10, a sliver of floor**: near (716, 1298) a strip about 2 px wide is left between the mound and the island's edge, as in earlier reviews. Not raised, for the same remark.
- **Loose ends and drops**: lint lists 10 free ends, all on pale lines of the central land where the 3D or the game map stops. The drops tool lists 229 beside walked floor. I did not measure them this time; the islands' outlines are unchanged in the pictures, and an earlier review measured 12 of the tallest as gaps and rocks in the rims.
""")
