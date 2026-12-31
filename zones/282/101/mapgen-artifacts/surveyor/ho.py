import json
H=[
{"id":"north-cliff-missing","text":"The cliff that closes the arena on the north is not in this map's geometry: the cut gives its two objects (0:20 eka1_sum02, 0:21 eka1_sum01) to map 282/0, and no trim can bring them back. The pictures therefore show bare lake up to a straight edge there. The rim is closed in the game. See it with --of zone on mg extract view and mg view. Read by eye from that picture, the foot of the cliff runs about through these map units: (164,154) (190,141) (230,140) (242,148) (258,150) (260,138) (269,134) (280,141) (295,134) (334,146). The better mend is in the cut: give both objects to 282/101 and run the survey again.","applies_to":{"box":[164,112,340,156]}},
{"id":"square-is-no-rim","for":["cartographer","reviewer"],"text":"The floor data is a flat square, 112 to 400 both ways, that runs on under and behind the cliffs. Its straight sides are the end of the data, not walls: do not draw them, nor the only line of the lakebed trim, which follows them. The rim is where the cliffs meet the lake in the arena trim. The lake corners behind the cliffs at the north-west and south-west lie outside the rim.","applies_to":{"box":[112,112,400,400]}},
{"id":"rim-gaps","for":["cartographer"],"text":"In the arena trim the wall lines miss the foot of the cliff along the south, from about (176,356) through both coves to (340,350); the line traced there runs higher up the cliff. Take the edge from the picture. Other tracing settings changed nothing. Lines far out on the snow slopes are the ends of the terrain.","applies_to":{"box":[176,345,345,398]}},
{"id":"lakebed-for-the-record","for":["cartographer","reviewer"],"text":"The lakebed trim removes the cliffs (0:9 to 0:19), the large rocks (0:95 to 0:97) and four pairs of small rocks (0:98, 0:204 to 0:206) only because the floor data runs on under them. All of them stay in the arena trim, and the drawing should keep them: raised ground nobody gets onto, F-05.","applies_to":{"box":[112,112,400,400]}},
{"id":"lake-is-floor","text":"The black and dark green ground round the island is the lake. The data marks no water surface, and the walkable floor is this flat ground at -1.4 yalm; the island in the middle rises to about 5 and is walkable too. Whether the lake is drawn as water or as floor is open: the data says floor. Use --filter dark to see the shallows round the island.","applies_to":{"box":[112,134,398,390]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Survey of Mount Kamihr, 282/101, r0

A battlefield: a dark lake with a small green island, rocks in the water and snowy cliffs round it. There is no game map, and there were no remarks or findings.

## Trims

- `arena`: nothing removed. It shows the lake, island, rocks and rim. Its target is the floor inside the cliffs, without the large rocks.
- `lakebed`: cliffs, large rocks and four pairs of small rocks removed. The floor data is a flat square that runs on under them, about a third of all floor. It has this trim so that no floor is written off as `notfloor`. It is not a rim to draw.

The cover passes; its numbers are in the cover run. Without `lakebed` 67.5 % of the floor shows.

## Problem outside the trims

The cliff on the north side (0:20, 0:21) belongs to map 282/0 in the cut, so the arena is open there in all pictures of this map. The trim cannot add it. The cut should give both objects to 282/101, and the survey should then run again. Until then `handoff.json` has the foot of the cliff, read by eye.

## Unsure

- Whether the floor under the cliffs and the large rocks should count at all. The data says players reach it and has no walls there; I did not see this tested in the game. If an editor rules it out, `lakebed` can go and that floor become `notfloor`.
- Whether the lake is drawn as water or as floor.
- The wall lines have gaps along the southern rim. waist_yalm, reach_yalm and ignore_objects_sq_yalm changed nothing, so the defaults stand.
''')
