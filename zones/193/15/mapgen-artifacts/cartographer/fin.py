import json
h=json.load(open('out/handoff.json')); h=[x for x in h if x['id']!='more-columns']
e={x['id']:x for x in h}
e['rock-columns']['text']="The 29 small closed outlines in the halls are standing rock columns that people walk round, no holes or pits, so they have no mark. The game map does not draw them. Ten came in with ten-free-columns: wall-23 to wall-32. wall-16, wall-17, wall-18 and wall-19 stand close to the wall on purpose: floor about 3 to 4 yalm wide runs on behind them, so none is joined to the wall. The thinner rocks still without an outline are under W-08's size: about 6 px across, 31 square px at most, where the ten have 54 to 71."
e['hall-ledges']['text']+=" The arrows already there stay where they are (ten-free-columns). wall-31 (875,1361) and wall-32 (1067,1361) now stand 15 px north of the ledges: please look whether an arrow touches one."
h.append({"id":"apparatus-room","for":["decorator","reviewer"],"applies_to":{"box":[576,1474,706,1534]},"text":"The round chamber and its small hall west of the tunnel are drawn on this map on purpose, though 193/14 has them too (strange-apparatus-room, E-16). The dashed tunnel runs into them without a fade, the door is a plain opening, and nothing leads on."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
ids=['wall-%d'%i for i in range(23,33)]
json.dump([{"id":"F003","reply":"fixed","text":"Each of the ten columns has one closed outline with bare paper inside, wall-23 to wall-32, in the shape of the height map, and floor-2 has an opening under each. None is joined to a wall: each has reached floor all round it. The 19 older columns are unchanged. The handoff more-columns is settled and taken out.","changed":ids+["floor-2"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 193/15, round r0 (regeneration ticket)

## ten-free-columns and F003: done

Each of the ten rock columns has one closed outline with bare paper inside, and the floor has an opening there. The shapes follow the height map.

| cell | column | id | size (px) | nearest other line (px) |
|---|---|---|---|---|
| G-8 | (843, 973) | wall-23 | 11 by 9 | 15, wall-16 |
| H-8 | (1077, 1075) | wall-24 | 11 by 9 | 15, wall-17 |
| F-10 | (825, 1290) | wall-25 | 9 by 7 | 30, wall |
| I-10 | (1096, 1290) | wall-26 | 9 by 7 | 11, wall-1 |
| F-11 | (811, 1326) | wall-27 | 10 by 9 | 31, wall-18 |
| I-11 | (1109, 1326) | wall-28 | 10 by 9 | 31, wall-19 |
| F-11 | (818, 1355) | wall-29 | 9 by 11 | 14, wall-18 |
| I-11 | (1102, 1355) | wall-30 | 9 by 11 | 15, wall-19 |
| G-11 | (875, 1361) | wall-31 | 10 by 9 | 16, ledge |
| H-11 | (1067, 1361) | wall-32 | 10 by 9 | 16, ledge |

None is taken into a wall: the data has reached floor all round each, and no unseen wall near it. I did not try it in the game.

## Nothing to do

- **ticket-2026-12-31**: its four columns (wall-16 to wall-19) are drawn and unchanged, as are the 15 older ones.
- **strange-apparatus-room**: the chamber, the small hall and the tunnel are drawn as the remark describes. I looked at them in the preview and changed nothing. A new handoff entry says that they are meant.

## Left out on purpose

- **Thinner rocks in the halls.** They are about 6 px across and cover 31 square px at most, where the ten cover 54 to 71. That is under the size in W-08.
- **20 low drops** that the check lists, the tallest 1.3 yalm. All lie within about 5 px of a drawn wall, as a bank at its foot, and such a bank has no line of its own.

## Unsure

- Whether a red arrow touches wall-31 or wall-32: I do not see the decorator's drawing. The handoff asks the decorator to look.

## Checks

`svgq.py finish`: lint, reach and doors are clean; drops lists the 20 above.
''')
