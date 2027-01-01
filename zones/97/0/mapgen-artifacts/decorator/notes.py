import json
p='out/handoff.json';h=json.load(open(p,encoding='utf-8'))
h=[e for e in h if e['id']!='shut-gates']
h.append({"id":"shut-gates","for":["reviewer"],"text":"The four gates _2p0 (D-4), _2p1 (C-7), _2p2 (C-8) and _2p3 (C-10) stand shut in mg view, a grille from pillar to pillar, so each has the two thin lines of R-03 (gate.d4, gate.c7, gate.c8, gate.c10), 2.5 px apart as the openings are 5 px wide. They are plain: no data here says whether one needs a key or an item. The lines lap 1 px over the ends of the gate wall, which is 3 px thick, so that they join it. svgq.py reach lists them as covering a narrow way: that is meant, the floor goes on through. The gate _2p4 at Castle Oztroja [S] is shut too, but it is the exit and gets no mark, as ticket-2026-12-31 says."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
open('out/report.md','a',encoding='utf-8').write('''
## Regeneration run of 2027-01-01, round r0
- ticket-2026-12-31: it holds for all four gates. Seen from both sides in mg view, a grille fills each from pillar to pillar: _2p0 in D-4, _2p1 in C-7, _2p2 in C-8 and _2p3 in C-10. Each now has two thin lines across its opening, 2.5 px apart and plain (R-03). The gate _2p4 is the exit to Castle Oztroja [S] and has no mark.
- spine-way-ticks-out: done in the last run, and still so; both dashed lines are gone.
- Nothing else changed: the new preview differs from the old one only at the four gates. All labels are clear, and all exits can be reached.
- Unsure of: whether all four open by examining them. The ticket describes the plain mark and no data here names a key or an item, so none is filled golden yellow.
- Unsure of: the look close up. The gate walls are short lines across the way, not walls along it as in the picture of R-03, so the two lines and the wall ends form a small box.
''')
