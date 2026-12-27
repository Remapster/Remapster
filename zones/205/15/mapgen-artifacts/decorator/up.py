import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pit-no-arrow':
        e['text']="The two openings beside the rock bridge get no red arrow and no fill from the decorator: they are drawn as holes now (F001), a hole gets no arrow (E-09, W-11), and compose fills it."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
i=t.index('## What I am unsure of')
t=t[:i].replace(', r0\n',', r1\n').replace('There were no remarks and no findings.','There were no remarks, and no findings for the decorator, in r0 and r1.')+'''## Round r1

The cartographer now draws the two openings beside the rock bridge as holes (F001). On the preview they are clearly darker than the chamber, and the bridge stands out between them. This settles two of my doubts from r0: a hole gets no red arrow, and the pit's tone is no longer too close to the chamber's. Nothing in `decor.svg` or `labels.json` had to change.

## What I am unsure of

- **The flat floor at -23.9** in the walkable data may be a lava surface. No picture shows one, so I drew none.
'''
open(p,'w').write(t)
