import json
M=json.load(open('scratch/marks.json'))
h=json.load(open('out/handoff.json'))
cells={'_2j0':'J-5','_2j1':'J-6','_2j2':'I-5','_2j3':'K-5','_2j4':'H-14','_2j5':'H-6','_2j6':'I-7','_2j7':'J-6','_2j8':'L-9'}
h=[e for e in h if e['id'] not in('shut-gates','shut-gates-open-how','tower-7')]
h.append({"id":"shut-gates","for":["decorator","reviewer"],"applies_to":{"box":[1074,605,1500,1752]},"text":
"Nine gates stand shut across an open way and need the mark of R-03 (ticket-2026-12-31): seen in mg view from both sides, _2j0 to _2j4 have shut wooden leaves and _2j5 to _2j8 a grille down to the ground. The marks go on decorations, so they are the decorator's and are not in this drawing. Walls and floor are ready: every gate is open, with wall on both sides. Each mark is two closed shapes, rm-f-ink, 1.5 px thick with 2.5 px between them, as all the ways are narrower than 12 px. These paths fitted in a test with compose: "+'; '.join(f'{k} ({cells[k]}): {d}' for k,d in M.items())+". The doors _2j9 (F-13) and _2ja (D-11) are the doors of the two exits to Crawlers' Nest [S] and get none."})
h.append({"id":"shut-gates-open-how","for":["editor","decorator"],"applies_to":{"box":[1074,605,1500,1752]},"text":
"How the nine gates of shut-gates open is not in the data given to the cartographer. They are taken as opened by examining them, so the marks are plain. If one needs a key or an item, or never opens, please say so: then it is golden yellow between the lines, or a wall line."})
h.append({"id":"tower-7","for":["reviewer"],"meant":True,"applies_to":{"box":[1117,853,1125,876]},"text":
"The inside of the two gate towers of _2j6, which nobody enters. They are new: this gate had no towers on the map, though it is built like the others."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F015","reply":"fixed","text":"wall-tdc0eb now runs in one straight line from (1033, 1592) to (1043, 1577), 18 px. The texture map and the height map both show the wall up to there.","changed":["wall-tdc0eb"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Rolanberry Fields [S], map 91/0: cartographer, r0

The drawing of the last run goes on, with only the changes below.

## Remarks

- **ticket-2026-12-31**, the gates: it holds for nine of the eleven doors. I looked at those nine in mg view from both sides.
  - `_2j0`, `_2j1`, `_2j2`, `_2j3` and `_2j4` have two wooden leaves, shut.
  - `_2j5`, `_2j6`, `_2j7` and `_2j8` have a grille down to the ground, from side to side.
  - `_2j9` and `_2ja` are the doors of the two exits to Crawlers' Nest [S]. They get no mark.
  - **The marks are not in this drawing.** R-03 puts them on `decorations`, which is the decorator's layer. The handoff `shut-gates` has the two shapes for each gate. I tried them once in the preview, where they fitted, and took them out again.
  - The walls had to change at two gates, so that they run on past the mark. `_2j6` has its two towers now, as the other gates of its kind do (`wall-910`, `wall-911`; `wall-6` is shorter and `wall-7` is gone). `_2j0` has a short pier on each side (`wall-912`, `wall-913`).
- **ticket-2026-12-31**, the field wall: done, see F015.
- **partings-ledge-closed**, **ledges-to-the-cliff**, **crystal-chain-walls**: done in the last run and not touched.

## Findings

- F015: `wall-tdc0eb` has its full length, from (1033, 1592) to (1043, 1577).
- F002, F004 and F005 stay fixed; nothing near them changed.

## Kept from earlier runs

- The ids of the crystal ridges are `wall-905` to `wall-908`, as compose refuses `chain-wall-1` and the like.
- The ponds are holes in the floor with no line, for the decorator.
- The coast comes from the game map, as the data has no sea. That map is only 512 px wide, so the coast may be a few px off.
- Market Bridge is on the game map only. The bridge to Sauromugue Champaign follows the angle of the data.
- No room is drawn: the floor behind door `_2j1` is the hollow inside of the fort wall.

## Unsure

- **How the nine gates open.** The data I have does not say. I took them as opened by examining, so the marks are plain. An editor who knows better should say so (handoff `shut-gates-open-how`).
- **The mark of `_2j1`** lies under the walk on top of the fort wall. I would still show it, as it is the gate of the fort.
- **The north tip of the ridge in K-10** (`wall-908`) is still open: a strip of grass about 3 yalms wide seems to lead round it. Nobody has tried it in the game that I know of.
- **ledge-4 as a drop.** By the data people can drop from the basin to the fields but not come back. This is not tested in the game.
- `svgq.py doors` still says "no line" for nine doors. Seven are gates between towers or wall ends, and two are the exits to Crawlers' Nest [S].
- `measure.py drops` still lists 49 short drops with no line. I did not look at each one again.
""")
