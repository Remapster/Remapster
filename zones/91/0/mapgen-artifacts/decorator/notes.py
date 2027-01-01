import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf8'))
h=[e for e in h if e['id']!='shut-gates-marked']
h.append({"id":"shut-gates-marked","for":["reviewer","editor"],"applies_to":{"box":[1074,605,1500,1752]},
"text":"By the remark ticket-2026-12-31 the nine gates _2j0 to _2j8 have the mark of R-03, two thin lines from wall to wall (gate.2j0.1 to gate.2j8.2). In mg view _2j0 to _2j4 have shut wooden leaves and _2j5 to _2j8 a grille down to the ground. The lines stand 2.5 px apart, as every way there is narrower than 12 px. All are plain: the remark names plain for gates opened by examining them, and nothing in the data here says how these nine open. Question to the editor: does any of them need a key or an item, or never open? The exit doors _2j9 and _2ja have no mark."})
json.dump(h,open(p,'w',encoding='utf8'),indent=2,ensure_ascii=False)
open('out/report.md','w',encoding='utf8').write('''# Decorator, map 91/0, round r0 (2027-01-01)

The work of the last run stays as it was. New are the marks at nine shut gates. No open findings.

## Remarks
- **ticket-2026-12-31:** it holds, and is done. I looked at each gate in mg view. _2j0 (J-5), _2j1 (J-6), _2j2 (I-5), _2j3 (K-5) and _2j4 (H-14) have shut wooden leaves; _2j5 (H-6), _2j6 (I-7), _2j7 (J-6) and _2j8 (L-9) have a grille down to the ground. Each now has two thin lines from wall to wall (R-03), 2.5 px apart, as the ways are narrower than 12 px. The places are those the cartographer worked out (shut-gates); in the preview all of them meet the walls.
  - _2j9 (F-13) and _2ja (D-11) have no mark: by the cartographer's note they are the doors of the two exits to Crawlers' Nest [S]. I did not look at them in mg view.
  - F015, the field wall in H-12, is the cartographer's: wall-tdc0eb now runs to (1043, 1577). No tree or label of mine is near it.
- **partings-drop-arrow** and **crystal-ridges-as-chains:** done in the last run, unchanged.

## What the checks still report
- `labels`: two exit names over water (`labels-on-sea` in the handoff); Brutus's Field 104 px from its anchor (`brutus-field-label`); the name Rolanberry Fields, which mg places, 96 px from its anchor.
- `decor-check`: the keep's fill meets its own wall (meant); the road touches one gate tower for 10 px.

## Unsure
- How the nine gates open is not in the data. They are drawn plain, as opened by examining them. One that needs a key or an item would be golden yellow between the lines; one that never opens would be a wall line. The handoff asks the editor.
- From the last run: the arrow at Fountain of Partings stands on the grid line at x 576, as the remark gives that spot; tree.14 stands 52 px from its earlier place; the two fountain names keep their leaders.
''')
