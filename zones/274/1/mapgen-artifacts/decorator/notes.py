import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='east-gate-nameless']
for e in h:
    if e['id']=='elevator-label':
        e['text']+=" The south one stands lower, at (1176, 980), as remark south-elevator-off-grid-line asks. svgq.py labels counts 0.3 px from the north one to wall-124; that is the text's box, the letters keep about 5 px, and the remark calls this label clear."
h.append({"applies_to":{"box":[920,412,936,430]},"for":["reviewer"],"id":"great-roots","text":"A small great-root, 10 px wide, stands in each of the six holes, as remark root-stencil asks: G-3, J-3, L-8, K-10, E-8, F-10. This goes before the dungeon page, which has no hanging roots drawn, and before the stencil's own size. The holes are unchanged."})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index('- The way out in the east leads'); j=s.index('- The drop in the corner halls')
s=s[:i]+s[j:]
s=s.replace('# Decorator, map 274/1, round r0','# Decorator, map 274/1\n\n## This run, round r0 (2026-12-31)\n\nBoth remarks are done; there were no findings.\n\n- root-stencil: the stencil great-root stands in the six chambers with a hole, its foot at the six places given, 10 px wide, upright. The holes keep their size, fill and line, which show on both sides of the stem.\n- south-elevator-off-grid-line: the south "Elevator" is centred at (1176, 980), between the grid lines. Its leader runs slanted from about (1151, 963) to the platform at (1120, 925).\n- The way out in the east has its name and arrow, placed by hand by an editor. They are unchanged, and the old note that it has no name is gone from handoff.json.\n- Everything else is as it was. The arrows in the corner halls stay: no ramp or stairs lead back up in those halls (E-09).\n\nUnsure:\n\n- The label check counts 0.3 px between the north "Elevator" and the chamber above it. In the picture the letters are about 5 px clear, and the remark calls that label clear, so I left it.\n\n## Run of 2026-12-27, round r0',1)
s=s.replace('## Round r1','## Run of 2026-12-27, round r1')
open(p,'w').write(s)
