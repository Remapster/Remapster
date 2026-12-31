import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
del h['north-branch']
h['passage-k5']={"id":"passage-k5","for":["decorator","reviewer"],"applies_to":{"box":[1340,560,1384,592]},"text":"The gate at 1376,576 is the passage to 62/1. By the remark passage-at-gate-k5 only a short open way goes on west of it, 32 px of floor in context. The chamber with its pool and the tunnel with a closed end, which the texture shows there, are left out: they belong to 62/1."}
h['doorways']['applies_to']['box']=[820,564,1382,1508]
h['doorways']['text']="At both doors, 1376,576 and 832,1504, the short straight strokes on both sides are the stone frames, 10 px open where the tunnel is 17 to 19 px wide."
h['no-exits']['text']="The only way in is the passage at 1376,576, which the brief has without an id, so svgq reach knows no exit and counts the whole floor as an island. That is no mistake in the drawing."
h['lava-pits']['text']="Every lava lake and pool is a closed pit line and compose fills it brown: lakes wall-8 and wall-9, pools wall-14 to wall-32 without wall-30. Nothing of the decorator's belongs on them: no gold, no fill, no edge."
h['lava-lake-rule']={"id":"lava-lake-rule","for":["reviewer","editor"],"applies_to":{"box":[708,1272,958,1469]},"text":"W-12 now says that a lake of lava is no pit (Spalose, 2026-12-29). The two lakes here, wall-8 and wall-9, are pits since F004 of 2026-12-27, to match the hall of 62/2. I left them, as no remark names them and both maps should change together. Should they stay brown?"}
json.dump(list(h.values()),open(p,'w'),indent=2)
open('out/report.md','w').write("""# Report, map 62/3, r0

## This round

- passage-at-gate-k5: done. The chamber west of the gate at 1376,576, its pool and the tunnel with the closed end are out. A straight way of 32 px goes on west from the gate, open at its end. compose dashes its sides, as it lies behind a door, and fades it out. The door frames stay.
- The rest of the drawing is as it was. The handoff is brought up to date.

## Checks

- Lint finds nothing, and both doors are open.
- The drops check lists 36 drops with no line. By their places they are mostly banks of pools and feet of cave walls that have a line close by, and two lie in the part taken out. I did not look at each one again.

## Different from the game map, as before

- The small lava pools and the rocks in the lakes are drawn, and the game map has neither.
- The south chamber is drawn whole, where the game map lets the way fade out near 832,1532.
- The rock in the two crescent pools is slimmer than it is, and four pools end on the cave wall.

## Unsure

- W-12 has said since 2026-12-29 that a lake of lava is no pit. The two lakes at F-11 and G-11 are pits since F004, to match 62/2. I left them and ask in the handoff (lava-lake-rule).
- The south chamber behind the door at 832,1504: the data has no passage there, so I kept it on this map.
- Settled: the surveyor notes that people cannot walk over the pools, tried in the game on 2026-12-27.
""")
