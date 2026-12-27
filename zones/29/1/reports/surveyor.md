# Survey of 29/1, Riverne - Site #B01, round r4

**The cover passes: islands 98.7 %, caves 99.0 %, all floor 98.8 %.** The pass has two limits:

1. It rests on marking a flat sheet of 2235 map units² as not floor.
2. It says nothing about the outer islands, which have no floor data on their ground. The cover counts only floor the data has.

In r0 to r3 the data had no reached floor. For r4 it was built again, with reach switched off in `frame.json`: now every surface counts as reached, and "players reach it" in the cover proves nothing.

## The trims

- `islands`: the main and small islands. Trees and bushes over the main island and its gullies are dropped; the game map draws none.
- `caves`: a cut at 4 yalms, for two short caves under the southern high ground. The game map does not draw them.

`islands` sets `city_shortest_line_yalm` to 7: 878 lines become 769, pieces under 8 yalms 109 become 25, for 1 % of the length.

## Taken out as not floor

- The flat sheet at -7.95 yalms, under and round the main island. Nothing is drawn at that height at the points probed, the 3D view from the plateau's foot shows only rock face, and part of the sheet hangs in empty air. Without this op the islands trim showed 85 % in the first cover of this round, before the trees were dropped.
- Floor on the large trees `_tu_w01_h` (18 map units²), several yalms over the ground.

"Floor no picture shows" lists only parts of the sheet.

## Still wrong in the data

- No floor on the ground of the small islands, at nine islands probed, home point 1 among them.
- Four western islands of the game map have no geometry; the geomagnetic fount lies by one of them.
- Square pieces of the southern high ground are missing.
- `brief.md` lists ordinary ground as pieces that cross the floor, because of the sheet below it.

## Remarks and findings

None were open.

## Unsure of

- Whether players can enter the two caves and walk on the central plateau at about (280,278). Reach is off, so the data does not tell.
- Whether this map should use the zone's northern copy of the land.
