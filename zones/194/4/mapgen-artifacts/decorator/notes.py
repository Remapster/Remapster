import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='gates-not-drawn':
        e['id']='gates-are-walls'
        e['text']="The fixed bars across two corridors, at (992, 1024) and (1120, 1088), never open. The cartographer draws each as one wall line, wall-911 and wall-912 (remark barred-gates, E-01). The decor adds nothing there on purpose: no gate lines (R-03), no barrier bar (E-15), no arrow and no label."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'
t=open(p).read()
t=t.replace("# Decorator, map 194/4, round r1\n\n## Findings\n","""# Decorator, map 194/4, round r0 of the regeneration run

## This round

- No remarks and no open findings for the decorator.
- The two barred gates, at (992, 1024) and (1120, 1088), are now wall lines in the floorplan (remark barred-gates). They need nothing from the decor, so `decor.svg` and `labels.json` are unchanged.
- Looked at the preview beside the game map: stairs, device steps, machine and both labels are clear of the new lines.
- The handoff entry that said the gates are not drawn is replaced.

## Findings of the last run
""")
t=t.replace("- The two barred gates, at (992, 1023) and (1120, 1088), are not drawn. Whether players can open them is unknown.\n","")
open(p,'w').write(t)
