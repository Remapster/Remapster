import json
json.dump([
{"id":"F004","reply":"fixed","text":"coast.north-west now ends at (742, 560) and coast.north-east at (1412, 598); both fade out over their last piece, as in the south. water.sea fades with them: west of the reef it ends at about x 600 to 660, and in the east it thins out into open sea below about y 612. The coast beside the reef has not moved. The tunnels of 54/1 at (1860-1984, 480-590) and of 54/3 at (410-500, 880-980) are clear of the sea.","changed":["coast.north-west","coast.north-east","water.sea"]},
{"id":"F005","reply":"partly","text":"The assumed coast between the headland and the reef is gone. West of the reef a short line, coast.reef-west, fades out at (634, 1078). The sea is now two waters with paper between them, and both tunnels lie clear of it. The cove has not moved and keeps its full strength; the south point has not moved either and fades at its end as before. What differs from the finding: the north side of the headland, coast.headland, fades from about x 342 and ends at x 400, not east of x 440. compose fades a coast where the sea's edge leaves it, and farther east that edge would run into the tunnel of 54/3. The 3D view shows no water north of the headland there. coast.south-west is split in three (coast.headland, coast.south-west, coast.south-point) so that the fade stays off the cove.","changed":["coast.south-west","coast.headland","coast.south-point","coast.reef-west","water.sea"]}
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='outer-coast':
        e['text']="The coast beyond the reef is drawn only near data and fades out on purpose where the data ends (remark assumed-coast, F004, F005): coast.north-west at (742, 560), coast.north-east at (1412, 598), coast.south at (938, 1556), coast.reef-west at (634, 1078), coast.headland at (400, 989) and coast.south-point at (426, 1386). The last piece of each is assumed. The headland and cove at about (326-467, 986-1304) follow the shore of map 54/3 (F002). Between them and the reef there is paper, as the 3D view of the zone shows neither shore nor water there, and tunnels of other maps run through it. Where the edge of water.sea has no line, its run is a choice, not a measured shore."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 54/2, r1

## Findings and remarks

- **F004**: fixed. The north-west coast ends at (742, 560) and the north-east coast at (1412, 598). Both fade out, and the sea with them.
- **F005**: partly. The assumed coast between the headland of 54/3 and the reef is gone, and the tunnels of 54/3 and 54/9 no longer lie in the sea. The north side of the headland fades out at about x 400, not east of x 440 as the finding has it: farther east the edge of the sea would run into the tunnel of 54/3.
- **assumed-coast**: done, now on all sides. Coast that no data shows is left only as the short last piece of each line, which fades out.

The sea is now two waters: one round the reef, one at the headland and cove of 54/3, with paper between them. The landmarks, timber, planks and the exit label Talacca Cove have not changed.

## Checked

The preview of the whole map, and the north and the south-west close up. `decor-check` and `labels` report nothing. The boxes of the tunnels named in the findings do not touch the sea.

## Unsure

- The water at the headland and cove belongs to map 54/3 and stands apart from the reef. It is kept because the finding asks for the headland, cove and south point to stay; it could go if this map should show the reef alone.
- Where the edge of the sea has no line, its run is a choice; no data shows it.
- The finished maps 54/1, 54/3, 54/10 and 54/11 are not in the sandbox, so the fade is not compared with theirs.
- The stacks, timber and planks are not on the game map. They can go if the map should stay closer to it.
""")
