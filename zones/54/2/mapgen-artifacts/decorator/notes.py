import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='outer-coast':
        e['text']="Four coast lines beyond the data (coast.north-west, coast.north-east, coast.south-west, coast.south) close off the land where the sea would otherwise end without a line (S-04, S-05). coast.south-west follows the shore of map 54/3 to about y 1300 (F002); the coasts in the north follow the zone's other maps loosely. For the remark assumed-coast the two southern lines now stop on purpose, at (426, 1386) and (938, 1556), and fade out over their last piece, which is assumed. South of them no data shows a shore: the edge of water.sea there has no line and fades, and below it is only paper. Its run is a choice, not a measured shore. Known and left as it is: two cave tunnels of other maps, at about (430-500, 880-980) and (535-620, 970-1040), reach north past coast.south-west, so they lie under the sea here. Neither is on this map."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 54/2, r0

## Remarks

- **assumed-coast**: done. The south-west coast stops at (426, 1386) and the south coast at (938, 1556); both used to run to the bottom edge of the map. Each line fades out over its last piece. Past the ends the edge of the sea has no line, bends away from the land and fades to paper. The south-west coast down to about y 1300, which map 54/3 shows, has not moved, nor have the two coasts in the north.

There are no open findings for the decorator. Everything else is as in the last run: the rest of the sea, two rock stacks, four groups of ship timber, the planks of the bridge to the west islet, and the exit label Talacca Cove.

## Checked

The preview of the whole map, and both coast ends close up. `decor-check`, `labels` and `leaders` report nothing.

## Unsure

- The finished maps 54/1, 54/3, 54/10 and 54/11 are not in the sandbox, so the fade is not compared with theirs.
- Both lines run a little into the assumed part (about 80 px in the south-west, 55 px in the south), so that the fade falls mostly there and not on the measured shore.
- The coasts in the north follow the zone's other maps only loosely. The remark does not name them, so they keep their full strength.
- Two cave tunnels of other maps, at about (430-500, 880-980) and (535-620, 970-1040), reach north past the south-west coast into the sea of this map.
- The stacks, timber and planks are not on the game map. They can go if the map should stay closer to it.
""")
