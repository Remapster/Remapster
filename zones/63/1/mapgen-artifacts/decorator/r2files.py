import json
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='lava-pools-drawn']
h.insert(0,{"id":"lava-pools-drawn","for":["reviewer"],"text":"All eleven lava pools are filled with rm-f-canopy up to the cartographer's lines; the game map draws none of them. The fills are on the drawing layer water only so that they lie under the wall lines: on decorations they cover half of each line. They are lava, not water. The rocks in the two round pools are plain outlines filled with paper; those in the three big ones are hall floor and have no lava on them.","applies_to":{"box":[780,970,1145,1385]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
old=["pool.west","pool.hall-1","pool.hall-2","pool.hall-3","pool.hall-4","pool.south"]
new=["lava.west","lava.hall-ne","lava.hall-se","lava.hall-w","lava.round-s","lava.round-e","lava.hall-1","lava.hall-2","lava.hall-3","lava.hall-4","lava.south"]
json.dump([{"id":"F003","reply":"fixed","text":"All eleven pools are filled with rm-f-canopy, each along the cartographer's closed line, and my six thin edges are out. The fills are on the drawing layer water, so that they lie under the wall lines and leave them whole. rock.pool-s and rock.pool-e stay as they are.","changed":new+old}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator report, map 63/1, round r2

There were no remarks.

- **F003:** fixed. All eleven lava pools are filled with ochre (rm-f-canopy) up to the cartographer's lines, and the six thin edges are gone.

What the decor holds now:

- **Lava pools:** eleven fills, and a small rock in each of the two round pools. The game map shows none of these.
- **Water:** none. The lava fills are on the drawing layer water only so that they lie under the wall lines.
- **Gorges:** nothing added. compose fills them as pits.
- **Stairs:** none. The climbs are ramps.
- **Labels:** none. The game map prints only the title, and the map has no exits to other zones.

## Unsure

- Maps 63/2 and 63/4 are not in this sandbox, so the match with their pools follows the text of F003 and was not compared by eye.
- The lava in the two gorges shows as brown pits, while the pools are ochre. The gorges are 27 yalm deep, so this seems right.
- The data lets people stand on level ground over the pools. Nobody has checked this in the game.
""")
