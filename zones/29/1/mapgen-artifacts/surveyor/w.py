import json
H=[
("data-no-reached-floor",None,"The data has no reached floor for this map: brief.md lists no level, walkable.geojson is empty, and the cover measures 0 of 0 and fails. No trim can change that. It has to be mended in the data (start points and floor data) before the drawing is trusted. Floor marked unreached here is the main island and is real, walked floor: draw it with full lines, not the paler ones for land nobody reaches.",{"box":[218,234,398,324]}),
("islands-without-floor-data",None,"The small islands round the main one have terrain in the pictures but no floor data at all, not even unreached. Six points on them were probed and all gave none; home point 1 at (168,259) is one of them. The game map draws them as floor. Take their outlines from the islands trim.",{"box":[140,175,450,300]}),
("west-islands-missing",None,"Four islands the game map draws at about (124,250), (102,292), (111,327) and (132,195) have no geometry in this map's data, nor in the whole zone's at that place. The geomagnetic fount marker (107,332) lies by the third. The zone's northern copy of the land has terrain for the first three, about 24 east and 200 south of it in map units (measured on 646 matching terrain pieces). Do not make them up from the game map without a decision.",{"box":[95,180,142,335]}),
("square-holes",None,"White squares and straight cut edges in the southern high ground, such as at (308,284), (268,308), (323,310) and along y 336 to 352, are missing terrain, not pits or walls. The game map draws nothing there; let the high ground fade out as it does.",{"box":[215,278,405,358]}),
("caves",["cartographer","reviewer"],"Two short caves the game map does not draw, both with floor data. West: mouth at (304,308), bends north, ends blind at (310,302). East: mouth at (344,316), bends south, ends blind at (342,323). Each goes on from the gully that leaves the main island there. Use the caves trim only inside its two target boxes: its cut at 4 yalms also slices the outer islands and the high ground, and the holes and square lines there mean nothing.",{"box":[298,298,350,326]}),
("wall-lines",["cartographer"],"The preview's lines on the hills and gullies are broken, and changing waist_yalm or reach_yalm changes no line: the natural tracer seems to have no reached floor to start from. Until the data is mended, follow the edge of the floor in the texture and height pictures; the game map fits it with no shift.",{"box":[218,234,398,324]}),
("floating-rocks",["cartographer","reviewer"],"The clusters of small rocks with bushes between the islands are scenery the game map does not draw. They are left in the pictures because they hide next to no floor. They bring many of the 875 lines of the islands trim.",{"box":[165,155,450,362]}),
("trims-remove",["reviewer"],"The islands trim removes nothing. The caves trim removes everything over 4 yalms, so the southern high ground, the hills and the central plateau that the game map draws show only in the islands trim.",{"box":[218,234,405,358]}),
]
json.dump([{k:v for k,v in dict(id=i,**{"for":f},text=t,applies_to=a).items() if v} for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 29/1, Riverne - Site #B01, round r0

**The cover does not pass, and no trim can make it pass.** The data has no reached floor: 0 of 0 map units². The trims are ready, but the data should be mended before the cartographer starts.

## What is wrong in the data

- No reached floor and no levels. The main island has floor data, all of it marked unreached.
- The small islands have terrain but no floor data where probed (six points, home point 1 among them).
- Four western islands of the game map, at about (124,250), (102,292), (111,327) and (132,195), have no geometry here. The geomagnetic fount (107,332) lies by one of them.
- Terrain is missing in squares in the southern high ground.
- The zone holds a second copy of this land to the north, which the maps 0 and 2 of the zone share. Moved by about (24, 200) map units it fits this one, and it has terrain for the first three western islands; none was found for the fourth. Which copy players walk on is not something I could settle here.

## The trims

- `islands`: nothing removed. The land lies open to the sky, and the main island fits the game map without a shift.
- `caves`: cut at the fixed height of 4 yalms. It shows two short caves under the southern high ground, at (304..310, 301..309) and (339..344, 315..323), which the game map does not draw.

Together they show 79.5 % of the unreached floor. The patches still listed lie at -7.9 to -3.9 yalms, under the ground of the hills and the central plateau. I took them for the underside of the floor data and gave them no trim; I did not look at each in 3D.

No `scenery`, `notfloor` or `tracing` is set. `waist_yalm` and `reach_yalm` changed no line. `shortest_line_yalm` 14 took 875 lines to 729; it is left at the default, to be tried again on mended data.

## Remarks and findings

None were open.

## Unsure of

- Whether the start points, the choice of copy or the missing terrain is the root of the empty floor.
- Whether players can enter the two caves. They join the gullies of the main island in the floor data.
- Whether the central plateau at about (280,278), 11 to 13 yalms high, is walked on. It is drawn on the game map and shows in `islands`.
""")
