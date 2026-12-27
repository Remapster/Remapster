import json
h=[
{"id":"platform-machines-left-out","for":["reviewer"],"text":"The small machines (about 2 px wide) and the two globes on each of the six platforms are not drawn: inside the platform's lines only about 5 px are free, and the game map shows none of them. Their steps are drawn.","applies_to":{"box":[848,720,1261,816]}},
{"id":"dome-simplified","for":["reviewer"],"text":"The domed machine in the round chamber is two circles, paper inside. The game map does not draw this chamber, so the shape follows the texture and the 3D view. The six small globes at its foot are left out, as they would run together at this scale. The sunken floor's south side is a ramp and has no stair lines.","applies_to":{"box":[844,652,884,692]}},
{"id":"stairs-past-exit","for":["reviewer"],"text":"The south stairs go on past the exit at y 850 to y 888, as the real flight does; this is meant.","applies_to":{"box":[1050,838,1062,888]}},
{"id":"lilac-tower-subtitle","for":["reviewer"],"text":"The game map prints ~Lilac Tower~ under its title banner. It names the whole map, not a spot on it, so it is not in labels.json. The preview shows no title, so whether the finished title carries it could not be checked here."},
]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 194/2, round r0

There were no remarks and no findings.

## Drawn
- Stairs: the three long corridors (west, east, south), the steps of the six platforms, and the short flight on the north side of the round chamber.
- Landmark: the domed machine in the round chamber, two circles with paper inside.
- Label: the exit East Sarutabaruta, on one line to the right of its arrow, where the game map prints it.
- No water, woods or gold buildings: the brief and the game map show none.

## Unsure of
- The machines on the six platforms are left out, as they are only about 2 px wide.
- "Lilac Tower", the game map's subtitle, is not a label. It belongs to the title, which the preview does not show.
- The long flights have one line per 5 px, fewer than the real steps (F-08).

## Checks
`svgq.py labels --full`, `leaders` and `decor-check` report nothing. The preview was compared with the game map over the whole drawn area.
""")
