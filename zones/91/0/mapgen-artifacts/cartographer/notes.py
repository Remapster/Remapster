import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if not e['id'].startswith('ridge-top') and e['id']!='pale-ridges']
for e in h:
    if e['id']=='ledges':
        e['text']="The rock ledges inside the field, ledge-1 to ledge-24 (10, 11, 13, 14 and 19 are gone: they are part of ledge-9, ledge-12 and ledge-18). By the remark ledges-to-the-cliff, 14 of them now run on at one end to the cliff and end on it: 2, 3, 5, 6, 7, 8, 12, 15, 17, 18, 20, 21, 23 and 24. Please check that no tree or label stands on the new pieces. Their other ends, both ends of ledge-1, 9, 16 and 22, and the opening between ledge-7 and ledge-8 near (1103, 1313) are open: people walk round there."
new=[
{"id":"crystal-chains","for":["decorator","reviewer"],"applies_to":{"box":[1340,780,1490,1365]},
 "text":"By the remark crystal-chain-walls, each crystal ridge is now one natural wall on its middle line, for the decorator's chain of crystals to lie over. The remark's ids chain-wall-1 to chain-wall-4 are refused by compose, so they are, in that order: wall-905 (K-7), wall-906 (K-8), wall-907 (L-8, L-9), wall-908 (K-10, K-11). ledge-25 to ledge-33 are gone. Four ends meet the rock wall: (1350, 787), (1432, 971), (1483, 1062) and (1344, 1361)."},
{"id":"crystal-way-round","for":["decorator","reviewer"],"applies_to":{"box":[1383,1276,1402,1296]},
 "text":"The north end of wall-908 stays open at (1388, 1289), 10 px short of the cliff line. A strip of grass about 3 yalms wide leads round the tip there, and it is the only way into the ground in K-11 east of the ridge. Let the chain of crystals end at (1388, 1289) and not close it."},
{"id":"partings-basin","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[480,1278,626,1470]},
 "text":"By the remark partings-ledge-closed, ledge-4 runs from wall to wall, so the basin of Fountain of Partings is cut off from the fields and reach calls exit z2j8 not reachable. That is meant: people come in by that exit in D-11."},
{"id":"partings-drop","for":["decorator"],"applies_to":{"box":[558,1284,620,1328]},
 "text":"The basin lies about 3 yalms higher than the fields north of ledge-4. By the data people can drop from the basin to the fields, but not get back up. Nobody tried it in the game as far as I know. If the feedback for you says nothing else, it is a drop for a red arrow (E-09), from the basin to the fields, for instance at (592, 1313)."},
{"id":"field-walls-longer","for":["decorator","reviewer"],"applies_to":{"box":[874,1164,1010,1550]},
 "text":"Three field walls are longer for F014: (950, 1165) to (963, 1178); (998, 1548) to (1008, 1534); (875, 1367) to (886, 1381). Please keep trees and labels off them."}]
json.dump(h+new,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F014","reply":"fixed","text":"The three walls have the full length the finding gives: wall-taae10 (950, 1165) to (963, 1178), wall-t57462 (998, 1548) to (1008, 1534), wall-t31c7b (875, 1367) to (886, 1381).","changed":["wall-taae10","wall-t57462","wall-t31c7b"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Rolanberry Fields [S], map 91/0: cartographer, r0

The drawing of the last run goes on, with only the changes below.

## Remarks

- **partings-ledge-closed**: done. `ledge-4` runs from the west wall to the east wall by the points given. The basin of Fountain of Partings is cut off from the fields, so `svgq.py reach` calls the exit in D-11 not reachable. That is meant.
- **ledges-to-the-cliff**: done. All 14 ledges run on by the points given and end on the cliff line. The ends and the opening that the remark wants open are open.
- **crystal-chain-walls**: done, with two things to know.
  - The ids are `wall-905` to `wall-908`, in the order of the remark. Compose refuses `chain-wall-1` and the like: it takes only `wall-`, `ledge-` or `floor-` and a number.
  - Four ends meet the rock wall. The second line stops on the wall at (1432, 971) and not at (1436, 979), which lies in the rock behind it. The north end of `wall-908` stays at (1388, 1289), 10 px short of the cliff line: see Unsure.
  - `ledge-25` to `ledge-33` are gone.

## Findings

- F014: the three field walls have their full length.
- F002 was about the outlines of the ridge in K-7. They are gone by the remark, so nothing can cross there.
- F004 and F005 stay fixed. `ledge-5` in F-10 now meets the cliff in the north, by the remark; its south end is open, so people still get round it.

## Kept from earlier runs

- The ponds are holes in the floor with no line, for the decorator.
- The coast comes from the game map, as the data has no sea. That map is only 512 px wide, so the coast may be a few px off.
- Market Bridge is on the game map only. The bridge to Sauromugue Champaign follows the angle of the data.
- No room is drawn: the floor behind door _2j1 is the hollow inside of the fort wall.
- The short spurs of the four pieces of fort wall are left out.

## Unsure

- **The north tip of the ridge in K-10** (`wall-908`). In the height map and in 3D a strip of grass about 3 yalms wide leads round it, at a slope people can walk. Joined to the cliff there, the line would shut off all the ground in K-11 east of the ridge. I left it open; nobody has tried it in the game that I know of.
- **The south end of `wall-907`** at (1471, 1107) is open too: the ground between it, the cliff and the gate is flat.
- **ledge-4 as a drop.** The basin lies about 3 yalms above the fields, and by the data people can drop down but not come back. I told the decorator; whether it works in the game is not tested.
- `svgq.py doors` still says "no line" for nine doors: each gate is an opening between two towers or wall ends.
- `measure.py drops` still lists many short drops, such as the sides of the gun platforms, the stairs of the fort wall and the sides of the crystal ridges. I did not look at each one again.
''')
