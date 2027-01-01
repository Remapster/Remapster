import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='camp-and-tree':
        e['text']+=" The camp's gate is drawn too (remark camp-gate)."
h=[e for e in h if e['id'] not in('camp-gate-meant','camp-names')]
h+=[{"id":"camp-gate-meant","for":["reviewer","cartographer"],"meant":True,"applies_to":{"box":[1404,1098,1444,1138]},
"text":"Meant: two plain thin lines across the way at door _270 are a shut gate that a player opens (R-03, remark camp-gate). The floor and walls run on through it. svgq.py reach names it as covering a narrow way."},
{"id":"camp-names","for":["reviewer"],"applies_to":{"box":[1324,1120,1705,1280]},
"text":"Meant: Azouph Isle Staging Point and Leujaoam Sanctum stand on the sea with a leader, where remarks staging-point-name and leujaoam-sanctum-name put them. So the label check reports water, the grid line y 1216 through Leujaoam Sanctum, the coast and wall-12 crossed, and a dot close to the tent. Leujaoam Sanctum has no exit arrow, as only an Assault leads through that way (N-01)."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; old=open(p).read()
old=old.replace('# Decorator, 79/1, regeneration round r0\n','## Regeneration run of 2026-12-30\n',1)
new='''# Decorator, 79/1, regeneration round r0 of 2027-01-01

Nothing in decor.svg or labels.json changed in this round: the map already looks as all five remarks ask. No findings were open.

- camp-gate: in place. Two plain ink lines, 1.5 px thick and 2.5 px apart, cross the way on both sides of y 1118. The walls and the floor go on through it.
- staging-point-name: in place. The name has two lines, left edge at x 1531, middle at y 1154, and a leader to 1424,1158. Azouph Isle stays.
- leujaoam-sanctum-name: in place. The name has two lines, left edge at x 1494, middle at y 1240, a leader to 1331,1176 and no arrow.
- one-way-arrows: the three arrows stand as asked, and the three ledges are drawn.
- bushes-not-hills: no hill or mountain is left; the 145 bushes are unchanged.
- handoff.json: new entries for the gate and the two names, which the checks report though they are meant.

Unsure, all of it as the remarks place it, so left alone:
- The dot of Azouph Isle Staging Point nearly touches the right foot of the tent. Moving the tent or the dot by a few px would part them.
- The dot of Leujaoam Sanctum lies on the right dashed side of the way, where it fades out, not in its middle. About x 1327 would be the middle.
- The grid line y 1216 runs through the top of Leujaoam Sanctum (N-05).

The notes below are from earlier runs. Where they say that the gate of the camp is left out, that no longer holds.

'''
open(p,'w').write(new+old)
