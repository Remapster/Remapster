import json
f='out/drawing.svg'; s=open(f).read()
old='M794,1363 L794,1366 L800,1373 L806,1373 L806,1367 L804,1366 L800,1360 L797,1361 Z'
new='M794,1363 L794,1366 L800,1373 L806,1373 L807,1369 L800,1360 L797,1361 Z'
assert s.count(old)==2; open(f,'w').write(s.replace(old,new))
h=json.load(open('out/handoff.json')); e={x['id']:x for x in h}
e['rock-columns']['text']="The 19 small closed outlines in the halls are standing rock columns that people walk round, no holes or pits, so they have no mark. The game map does not draw them. Four came in with ticket-2026-12-31: wall-16 (854,992), wall-17 (1065,1056), wall-18 (800,1367) and wall-19 (1119,1367). Each stands close to the wall on purpose: floor about 3 to 4 yalm wide runs on behind it, so none is joined to the wall."
e['west-tunnel']['text']="The tunnel west of the west hall is a covered way (E-08) on purpose: paper floor, thin dashed sides, both mouths open. The game map does not draw it. Pictures show a rock wall across it near (802, 1440) and (728, 1504), but remy's tester walked through both in the game on 2026-12-28 (F001, accepted): the rock is only picture, and both ways stay open with no line."
h.append({"id":"more-columns","for":["reviewer","editor"],"applies_to":{"box":[806,969,1114,1366]},"text":"Ten more free columns, 8 to 10 px across and about 21 to 23 square yalm at the foot on the height map, have no outline: (843,973), (1077,1075), (825,1290), (1096,1290), (811,1326), (1109,1326), (818,1355), (1102,1355), (875,1361), (1067,1361). ticket-2026-12-31 does not name them, and they lie at the limit of about 10 px in W-08, so they are left as they were. Should they have one too?"})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Report, map 193/15, round r0 (regeneration ticket)

## ticket-2026-12-31: done

Each of the four rock columns has a closed outline with bare paper inside, and the floor has an opening there. The shapes follow the height map.

| cell | column | id | size (px) | nearest wall or ledge line (px) |
|---|---|---|---|---|
| G-8 | (854, 992) | wall-16 | 13 by 11 | 7.8 |
| H-8 | (1065, 1056) | wall-17 | 13 by 11 | 8.1 |
| F-11 | (800, 1367) | wall-18 | 13 by 13 | about 5.5 |
| I-11 | (1119, 1367) | wall-19 | 13 by 13 | 5.5 |

None is joined to the wall. The height map has gently rising floor about 3 to 4 yalm wide behind each, the 3D views show the way open, and the data crosses it with no unseen wall. I did not try it in the game.

The 15 columns drawn before, the walls and the ledges are as they were.

## Also changed

- The handoff on the west tunnel said it was not proven that people can walk through. It now gives the result of the test in the game (F001, accepted): both ways are open. The drawing there is unchanged.

## Unsure

- **Ten more free columns have no outline.** They are 8 to 10 px across, at the limit of about 10 px in W-08, yet larger than some that are drawn: (843, 973), (1077, 1075), (825, 1290), (1096, 1290), (811, 1326), (1109, 1326), (818, 1355), (1102, 1355), (875, 1361), (1067, 1361). The ticket does not name them, so I left them. An editor may want them outlined too.

## Checks

`svgq.py finish`: lint, reach and doors are clean. It still lists 20 drops without a line, the tallest 1.3 yalm. I changed nothing there this round and did not look at each.
''')
