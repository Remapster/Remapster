import json
json.dump([{"id":"F014","reply":"fixed","text":"one-way-h5 is 2 px farther south, at (1078, 669), and one-way-m6 2 px farther north, at (1654, 739), both in the same size and direction. At 1 px the tails would have only about 1.1 and 1.4 px free; at 2 px about 1.9 px are free at the tail of -h5 and 2.1 px at its head, 2.3 px at the tail of -m6 and 2.8 px at its head.","changed":["one-way-h5","one-way-m6"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
e=[x for x in h if x['id']=='one-way-steps'][0]
i=e['text'].index(' one-way-g12 crosses at')
e['text']=e['text'][:i]+" Three are moved a little from the spots in the remarks, to keep about 2 px free on both sides: -g12 to (842, 1501), 3 px south (F011), -h5 to (1078, 669), 2 px south, and -m6 to (1654, 739), 2 px north (F014). -e7 and -b7 stand exactly where the remark puts them; their tails have about 1 px and 1.5 px free to the wall."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 62/1 Halvung, round r1

## Findings

- F014, fixed: the red arrow at H-5 is 2 px farther south, at (1078, 669), and the one at M-6 2 px farther north, at (1654, 739), in the same size and direction. About 2 px are now free on both sides of each. The 1 px of the finding would have left 1.1 and 1.4 px at the tails.
- F011, fixed in round r0: the red arrow at G-12 is 3 px farther south, at (842, 1501).

## Remarks

- tunnel-step-arrows, done: small red one-way arrows (K 0.4) at E-7 (650, 860) pointing west and B-7 (246, 860) east, unchanged, and at H-5 pointing east, now 2 px south of the spot named, for F014.
- tunnel-step-arrows-m6-g12, done: the same arrow at M-6 pointing east, 2 px north of the spot named, for F014, and at G-12 pointing west, 3 px south of it, for F011.

## Unchanged

- The exit labels and their arrows, and the cauldron. All seven labels are clear in the new preview.
- The cartographer shortened the way past the exit at J-7 (F013). The exit's name and arrow do not touch it and stay.
- The passage at L-5 (passage-at-gate-l5) needs no label or arrow.

## Unsure

- The tail of the arrow at E-7 has about 1 px free to the wall, that at B-7 about 1.5 px; E-09 asks for about 2 px. No finding names them, and they stand where the remark puts them, so they stay.
- Only the step at E-7 was tried in the game. The other four rest on the data and on being the same tunnel piece.
- Three Mount Zhayolm labels stand close together in the middle, where the game map prints one for four exits.
""")
