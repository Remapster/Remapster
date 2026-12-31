import json
d={"format":"remapster-review-delta/1",
"summary":"The remark deck-spur-arrows is carried out: a small red one-way arrow stands across the end line of each of the three spurs of the round platform, and nothing else of the map got lost. The map follows its original and shows what this zone has otherwise. Only the three low blemishes for compose are left.",
"remarks":{"decorator:deck-spur-arrows":"followed"},
"coverage":{
"S1":"The three arrows sit at (1056,953), (1056,1031) and (1094,992), point outwards, with the tail on the spur and the head past the end line; the end lines stay and the west bridge has no arrow. stops.geojson has a drop of 21 yalms with no way back at each. The south and east heads cross the pool's edge because the shore is that close; they stay easy to read. Platform, closed pool, covered stairway and its 20 stair lines are right. wall-1 is the pool's small south-east bay, on the original too. F003 and F005 are still so.",
"S2":"The bridge, the room and its one fire stand fit the data; door _kr1 is that stand's plate in the middle of the room, so no wall has to open for it. The pale patch of F004 is still there.",
"whole":"Beside the original only the listed places differ: the platform with its west bridge and arrows, no bridge to the east shore, the longer south stairway, one fire stand for two braziers. The reached floor shows no other way, wall or water. The game map still has the east bridge's pale gap, but the data has nothing crossing there. No exits to other zones, so no names or exit arrows to check."},
"new":[],
"changes":[
{"id":"F003","status":"open","why":"wall-7 and wall-8 still stop at y 1054 at full strength, with no fade; lint names the same loose end. At zoom 10 the floor between them is also a trace darker than the gallery round it"},
{"id":"F004","status":"open","why":"the lighter patch with straight edges is still there from about (1140,986) to (1169,1003), faint but visible at zoom 8"},
{"id":"F005","status":"open","why":"wall-t3942e is still two faint, unbroken pieces from x 986 to 1007 and dashed at full strength west of them"}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review of 99/5 after the remark on the platform's spurs

The remark `deck-spur-arrows` is carried out: each of the three spurs of the round platform has its small red arrow, pointing outwards across the end line. The end lines are still there, and the bridge to the west gallery has no arrow. The rest of the map kept what it had. I raised nothing new. Three low findings stay open, all for compose: the south way ends without a fade (F003), a pale patch lies at the start of the east bridge (F004), and a covered line loses its dashes beside the south way (F005).

## Routes

- Passage to 99/2 (960, 928) to the platform, by H-7, H-8: along the west gallery and over the bridge. Clear; the gallery's inner edge reads as closed.
- Platform to the garden, by the three spurs in H-7, H-8 and I-8: the arrows now say that one can only drop down. Before, the spurs ended without a reason.
- Passage to 99/2 to the east room, by H-7, I-7, I-8, J-8: open all the way; the patch of F004 lies on it and closes nothing.
- Passage to 99/1 (960, 1056) to the garden, by H-8: dashed under the gallery, open at its mouth. F005 lies on it.
- Garden to the passage to 99/1 (992, 1088), by H-8, H-9: down the covered stairway and on under the gallery. F003 lies at its end.
- Garden, north-west part, under the bridge: people walk on below it, as the handoff `garden-under-bridge` says.

## What I am unsure of

- **Arrow heads on the pool's edge.** The south and east heads cross the shore line, because the shore is only a few px past those spurs. I took it as fine: the remark gives the places and the size, and 0.3 is the smallest allowed.
- **Map 6 of the zone.** The remark says it has the same three arrows. This folder has only map 5, so I could not compare the two.
- **One palm.** The texture shows several palms. This one came from master and the last review accepted it.
- **Drops.** The tool lists 24 without a line that the original does not have. I judged them by the height map, the crops and the handoffs (ground under the gallery, tree rings, columns, spots beside a drawn line), and looked at none of them in 3D.
- **Symbol of the levels beside the title.** It shows this map as the lowest level, while one passage goes 16 yalms down to 99/1. An editor may want to check it.
""")
