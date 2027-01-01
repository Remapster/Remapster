import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='east-gate-shut']
h.append({"id":"east-gate-shut","for":["editor","reviewer"],"applies_to":{"box":[1144,1110,1156,1130]},
"text":"The gate _4k0 stands across the way to 164/2 at about (1150, 1120), 6 yalms wide, and the geometry shows it shut. No remark says how it opens, so no gate is drawn and the way stays open. Question for the editor: is it a shut gate for R-03, and does it need a key, a lockpick or an item (golden yellow between the lines, and a sack or key by E-14), or does it open and shut by itself (E-01, drawn open as now)? The same gate is the west gate of 164/2, so both maps need the same answer."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
head="""# Decorator, map 164/1

## This run, r0 (2026-12-31)

No findings and no remarks for the decorator. Nothing in `decor.svg` or `labels.json` was changed.

- **east-way-covered** is the cartographer's: floor-10 has `data-covered="yes"`, and in my preview both its sides are dashed from x 1150 and fade out. No decor or label lies on it.
- The preview still has all 41 stair lines and 12 pillars, and the exit label is clear.
- **Open question**: the gate _4k0 at (1150, 1120) looks shut in the geometry, but no file here says how it opens. I drew no gate (R-03) and ask the editor in `handoff.json` (east-gate-shut).

## Run of 2026-12-27, rounds r0 and r1
"""
old="# Decorator, map 164/1, rounds r0 and r1\n"
assert s.startswith(old)
open(p,'w').write(head+s[len(old):])
