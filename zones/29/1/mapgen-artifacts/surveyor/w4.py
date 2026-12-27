import json
M=[218,234,398,324]
H=[
("islands-without-floor-data",None,"The small islands still have no floor data on their ground: all eight probed on the ground gave none, home point 1 at (168,259) too. The cover passes without them because it counts only floor the data has. They are real floor of the map and the game map draws them. Draw them from the islands trim; do not leave them out because walkable.geojson has none.",[140,175,450,300]),
("west-islands-missing",None,"Four islands the game map draws at about (124,250), (102,292), (111,327) and (132,195) have no geometry here. The geomagnetic fount marker (107,332) lies by the third. The zone's northern copy of the land, about 24 east and 200 south of it when moved onto this one, has terrain for the first three. The cover does not see this gap. It needs the data mended or an editor's decision.",[95,180,142,335]),
("sheet-not-floor",None,"The data has a flat floor at -7.95 yalms under and round the main island, 2235 map units² of it. It is marked as not floor: nothing is drawn at that height, and where it reaches past the land it hangs in empty air. The dark band it makes in the floor pictures outside the land's edge is no ground: end the floor at the edge of the drawn land. The cover passes only with it left out, so please check this judgement.",M),
("false-bridges",["cartographer","reviewer"],"brief.md lists parts of the main island as level 1 pieces, many marked as crossing the floor (P8, P16, P21, P22, P25, P27, P30, P35, P40, P41). They look like level 1 only because the sheet at -7.95 lies under them. They are the island's ordinary ground at its edge, no bridges: no bar and no walls-hidden for them. The plateau P11 has no way under it either.",M),
("square-holes",None,"White squares and straight cut edges in the southern high ground, such as at (308,284), (268,308), (323,310) and along y 336 to 352, are missing terrain, not pits or walls. The game map draws nothing there; let the high ground fade out as it does.",[215,278,405,358]),
("caves",["cartographer","reviewer"],"Two short caves the game map does not draw, both with floor data. West: mouth at (303,308), bends north, ends blind at (310,302). East: mouth at (345,316), bends south, ends blind at (342,323). Each goes on from the gully that leaves the main island there. Use the caves trim only inside its target boxes: its cut at 4 yalms also slices the hills and outer islands, and the holes and square lines there mean nothing.",[298,298,350,326]),
("floating-rocks",["cartographer","reviewer"],"The clusters of small rocks with bushes between the islands are scenery the game map does not draw. They stay in the pictures because they hide next to no floor, but they bring many of the wall lines.",[165,155,450,362]),
("trims-remove",["reviewer"],"The islands trim removes trees and bushes of the main island only; the game map draws none. The caves trim removes everything over 4 yalms, so the hills, the central plateau and the southern high ground that the game map draws show only in the islands trim.",[218,234,405,358]),
]
json.dump([{k:v for k,v in {"id":i,"for":f,"text":t,"applies_to":{"box":b}}.items() if v} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 29/1, Riverne - Site #B01, round r4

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

- No floor on the ground of the small islands, at eight islands probed, home point 1 among them.
- Four western islands of the game map have no geometry; the geomagnetic fount lies by one of them.
- Square pieces of the southern high ground are missing.
- `brief.md` lists ordinary ground as pieces that cross the floor, because of the sheet below it.

## Remarks and findings

None were open.

## Unsure of

- Whether players can enter the two caves and walk on the central plateau at about (280,278). Reach is off, so the data does not tell.
- Whether this map should use the zone's northern copy of the land.
""")
