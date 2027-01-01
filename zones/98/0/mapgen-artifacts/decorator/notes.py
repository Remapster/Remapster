import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='shut-gates']
h.append({"id":"shut-gates","for":["reviewer"],"applies_to":{"box":[697,742,1447,1373]},
"text":"By remark ticket-2026-12-31 (R-03) the gates _2q0 to _2q5 each have two thin lines across the opening. mg view from both sides shows all six shut: a grille in _2q3 and _2q4, a closed double door in the other four. The openings are 6 to 7.6 px wide between the wall ends, so the lines stand 2.5 px apart. These walls run across the way, not along it, and are 3 px thick, so the two lines lie along both faces of the wall and run 1 px past its ends to join them: at high zoom this looks like a small frame. At _2q2 each line stands at one of the rampart's two walls, over the walk on top. They are plain, as the remark says the gates open by examining; the data here cannot confirm that. The doors _2q6 and _2q7 at Garlaige Citadel [S] are exits and have none."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 98/0, round r0 (regeneration ticket of 2026-12-31)

## Changed

- Remark ticket-2026-12-31 (R-03): the six gates _2q0, _2q1, _2q2, _2q3, _2q4 and _2q5 now have two thin lines across the opening, from wall to wall. I looked at each from both sides in the 3D view, and all six are shut: _2q3 and _2q4 by a grille, the others by a closed double door. The openings are narrower than 12 px, so the lines stand 2.5 px apart. They are plain, with no yellow and no sack.
- The two doors at Garlaige Citadel [S] are exits and have no mark.

Water, landmarks, the road, all other decorations and all names are as they were.

## Unsure

- That all six gates open by examining comes from the remark. The data here does not say whether one needs a key or an item.
- At _2q2 the walk on top of the rampart runs over the gate. The lines are drawn over the walk, so that the gate shows.

Still open from the last run:

- Whether the eastern Garlaige name may stand on the sea with a long arrow. On the land its number has no free place.
- Whether the campaign fort's landmark is wanted, as the game map does not show it.
""")
