import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='ramp-drop-arrow-on-pit']
h.append({"id":"ramp-drop-arrow-on-pit","for":["reviewer"],"applies_to":{"box":[1038,1160,1066,1176]},
 "text":"The red one-way arrow from the ramp into the west pit is asked for by the remark ramp-drop-arrow (Bev). It is meant, though a pit has no arrow as a rule (E-09) and bridge-pits asks for nothing on the brown. It is rm-one-way at scale 0.44, about 22 px long, with its anchor on (1048, 1168) as the remark gives it. The shaft of the arrow crosses the edge at about y 1168, inside the 1164 to 1171 of the remark; the head is 9 px high and lies over the pit, its lower wing reaching y 1173, next to the edge line."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
# Regeneration run of 2026-12-31, second ticket, r0

One remark, no findings. labels.json is unchanged; decor.svg has one new shape.

- ramp-drop-arrow (Bev): done. One small red one-way arrow, `ramp-drop.arrow`, points east across the edge between the ramp and the west shaft at (1048, 1168). It is about 22 px long, tail on the ramp, head over the shaft. Pit, ramp and lines are as they were.
- Unsure: the arrow crosses the edge inside y 1164 to 1171, but its head is 9 px high, so the lower wing reaches y 1173 and touches the edge line. Only a shorter arrow would avoid that.
- `svgq.py leaders` still reports the leader of Breakaway Bridge, as before; see handoff `bridge-leader`.
- What the earlier rounds list as unsure still holds.
''')
