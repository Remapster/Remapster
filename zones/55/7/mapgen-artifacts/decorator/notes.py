import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='east-coast-line':
        e['text']="The coast from the wall at (1383,879) south to (1359,926), round the knoll at about (1339,937) and on to (1384,1008) is mine; the floorplan has no wall there (S-04). It follows the shore in the geometry of the whole zone. The game map's line ends at about (1359,926); the part south of that is added for F003, as a boundary of the sea without a line showed as an edge there. Its free end is meant: the sea has nearly faded out beside it. The land east of it, south of the mouth, belongs to 55/8."
        e['applies_to']={"box":[1335,876,1390,1012]}
h=[e for e in h if e['id']!='stern-step-plain']
h.append({"id":"stern-step-plain","for":["reviewer"],"applies_to":{"box":[738,1310,758,1344]},"text":"The last step at the wreck's stern has no stair lines on purpose, though the texture shows treads there: ticket-2026-12-31 asks for it. The nine stair lines farther forward stay."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The bare edge is gone, but not by reaching farther east: I tried three such shapes, and each made the edge longer or stronger in the preview, as the fade is still strong near the end of the coast line. Instead coast.east now goes on along the real shore of the zone's geometry, from (1359,926) round a knoll to (1384,1008), and the sea ends at that line (S-04). At the new free end the colour has nearly faded out. The old part of the line is unchanged. The game map does not print the added part.","changed":["water.sea","coast.east"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 55/7, regeneration run, r0

Remark ticket-2026-12-31: done for my files. The two lines stair.wreck-10 and stair.wreck-11 at the wreck's stern are out. ledge-4 and ledge-5 are already gone from the floorplan, and ledge-3 is the one line across. The other nine stair lines stay.

Finding F003: fixed, in another way than it proposes. A sea that reaches farther east showed a longer or stronger edge in the preview. The east coast line now goes on along the real shore, from (1359,926) to (1384,1008), and the sea ends at it.

As before:
- Sea: one plain wash along the south and east coast, with the pools between the shores. It stops at floor, bridges and rocks, and runs on under the three plank ways that lead off the map.
- Labels: none. The game map and the brief name no place, sea or exit.

Unsure:
- The added coast is not on the game map, whose line ends at about (1359,926). I read its points by eye from the 3D view of the whole zone, so they may be a few px off.
- At the new free end a very faint trace of the sea's edge is left; I saw it only with the contrast stretched.
""")
