import json
json.dump([{"id":"F011","reply":"fixed","text":"The arrow is 3 px farther south, crossing ledge-79 at (842, 1501), in the same size and direction. At 2 px the tail would have only about 1.4 px free to wall-t6c40b; at 3 px about 2.3 px are free there and 2.5 px between the head and the south wall.","changed":["one-way-g12"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
e=[x for x in h if x['id']=='one-way-steps'][0]
e['text']+=" one-way-g12 crosses at (842, 1501), 3 px south of the spot in tunnel-step-arrows-m6-g12, to keep about 2 px free on both sides (F011). The other four stand exactly where the remarks put them. The tails of -h5 and -m6 have less than 1 px free to the wall by measurement, -e7 about 1 px and -b7 about 1.5 px; there is room on the other side if you want them moved too."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 62/1 Halvung, round r0

## Findings

- F011, fixed: the red arrow at G-12 is 3 px farther south, at (842, 1501), in the same size and direction. About 2.3 px are free at its tail and 2.5 px at its head. The 2 px of the finding would have left only 1.4 px at the tail.

## Remarks

- tunnel-step-arrows, done, unchanged: small red one-way arrows (K 0.4) at E-7 (650, 860) pointing west, B-7 (246, 860) east and H-5 (1078, 667) east.
- tunnel-step-arrows-m6-g12, done: the same arrow at M-6 (1654, 741), pointing east, unchanged, and at G-12, pointing west, now 3 px south of the spot named, for F011.

## Unchanged

- The exit labels and their arrows, and the cauldron. All seven labels are clear in the new preview.
- The passage at L-5 changed in the drawing (passage-at-gate-l5). It needs no label or arrow, and no decor lies there.

## Unsure

- The tails of the arrows at H-5 and M-6 have less than 1 px free to the wall, that at E-7 about 1 px, and that at B-7 about 1.5 px. They do not touch, and they stand where the remarks put them, so they stay. E-09 asks for about 2 px; 1 to 2 px towards the other wall would give it.
- Only the step at E-7 was tried in the game. The other four rest on the data and on being the same tunnel piece.
- Three Mount Zhayolm labels stand close together in the middle, where the game map prints one for four exits.
""")
