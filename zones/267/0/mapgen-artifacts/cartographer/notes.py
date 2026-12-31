import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('cave-drop-ledges','drop-only-north','drop-only-west','drop-only-southwest')]
h.append({"id":"cave-drop-ledges","for":["decorator","reviewer"],"applies_to":{"box":[804,908,1178,1356]},"text":"F004, W-05: a ledge line runs across each of the eleven cave mouths that end in a drop (wall-72 to wall-82), under the red arrow. The arrows of remark cave-drops-one-way stay. All other cave mouths are level and stay open. svgq reach does not count one-way drops, so it calls exit z7f2 and two fields cut off. With the drops in their direction, each of these parts can be entered and left: see the three entries drop-only-*."})
def m(i,b,t): h.append({"id":i,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},"text":t})
m("drop-only-north",[968,684,1198,967],"Closed by ledges on purpose (F004). People drop in from the cave at H-7 (wall-74) and drop out at I-8 (wall-76). Its walls have full strength.")
m("drop-only-west",[792,990,875,1133],"Closed by ledges on purpose (F004). People drop in from the cave at F-8 (wall-72) and drop out at G-9 (wall-73). Its walls have full strength.")
m("drop-only-southwest",[728,1218,875,1460],"Exit z7f2 and the fields by it are closed by ledges on purpose (F004). People drop in from the cave at G-10 (wall-79) and drop out at G-10 farther south (wall-80). The exit is in use.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
ids=[f"wall-{i}" for i in range(72,83)]
json.dump([{"id":"F004","reply":"fixed","text":"Each of the eleven mouths has a short natural wall across it, on the edge of the drop, with both ends on the side walls, at the places you named. Only at F-8 the west end is 1 px farther north, at (813, 993), so that no stub of wall-28 pokes out past the line. Side walls, dashes and floors are unchanged. svgq reach now calls exit z7f2 and two fields cut off, as it does not count one-way drops. I checked them with the drops in their direction: each can be entered and left.","changed":ids}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Kamihr Drifts, map 267/0: cartographer, round r0

This run went on from the drawing of 2026-12-30. Only the eleven cave mouths below changed.

## Remarks and findings

- **F004**: fixed. Rule W-05 asks for a ledge line where a covered way ends in a drop. Each of the eleven cave mouths that end in one now has it, from side wall to side wall (wall-72 to wall-82): F-8, G-9, H-7, H-8, I-8, H-9, I-10, two in G-10, H-10 and H-11. `stops.geojson` has drops at these eleven mouths and nowhere else, so the other mouths stay open. At F-8 the line's west end is 1 px north of the place the finding names, so that no stub of the side wall pokes out.
- **west-cave-closed** and **snow-bank-closed**: done in the last run, unchanged.

## Checks

I looked at the preview of the whole map, and closely at each of the eleven mouths. The preview has no red arrows: those are the decorator's.

- `reach`: it does not count one-way drops, so with the new lines it calls three parts cut off: the field in the north middle, the west end of the west field, and the south-west with exit z7f2. I checked them with the drops in their direction: people can drop into each and out of each. The handoff says that they are meant. The snow bank and the field behind the ice are islands as before, on purpose.
- `lint`: 8 loose ends, none at the places changed. Six are ends of the ice faces, two are the open west gate.
- `doors`: `_7f3` and `_7f4` are named, as in the last run. I did not change anything there.
- `drops`: 184 beside walked floor have no line, as before, the tallest 9.5 yalms, at the ice spires. I did not go through them again.

## Unsure

- Between each new line and the first dash, 1 to 3 px of the way have no side line: compose cuts the short ends of the side walls behind the ledge. It hardly shows at normal size.
- The west gate at (790, 1036) is still open. The brief lists a way to Outer Ra'Kaznar there, set by hand and not exact, and the data has no floor past it. If the gate never opens, E-01 asks for a wall line.
- Whether the hollow south of the east field is a pool or a dry pit.
- The way past z7f2 follows the rock only to about x 755. Its direction from there to x 733 is a guess.
''')
