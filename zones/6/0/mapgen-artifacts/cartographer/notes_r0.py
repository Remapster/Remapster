import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='cave-ledge':
        e['text']="ledge-1, the ledge on the east side of the cave, is about 1.5 to 2 yalms high. Both its ends are open on purpose: at the north end, near (973,553), and at the south end, near (975,649), the ground becomes a slope. The strip between it and wall-1 is higher floor. svgq.py lint calls the north end a gap to wall-1; it is none. The way back up is in the same cave, so no red arrow (E-09)."
        e['applies_to']={"box":[970,550,1016,652]}
i=[e['id'] for e in h].index('cave-ledge')
h.insert(i+1,{"id":"bend-ledge","for":["decorator","reviewer"],"text":"ledge-2 is the edge of a rock shelf along the foot of wall-3, 1.2 to 1.5 yalms high. Both ends are open on purpose, as people can walk round them; svgq.py lint calls them gaps to wall-3, about 10 px wide. No red arrow (E-09).","applies_to":{"box":[1144,1394,1170,1430]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"North of (992,612) ledge-1 now follows the step by (991,584), (984,574) and (975,563) to an open end at (973,553). The heights, read every 4 px, agree with these points. The part south of y 612 is unchanged.","changed":["ledge-1"]},
{"id":"F002","reply":"fixed","text":"New ledge-2 from (1146,1396) by (1149,1410) to (1165,1427), both ends open. The heights, read every 4 px, agree with these points. wall-3 is unchanged.","changed":["ledge-2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
old="- Small rises in the tunnel's bend at (1090, 1430) and (1155, 1410), 1.2 to 1.5 yalms and partly sloped, have no line."
assert old in r and "No remarks and no findings were open. " in r
r=r.replace("No remarks and no findings were open. There is","""## This round: ticket-2026-12-31
- F001: the north end of ledge-1 now bends north-west along the step, to an open end at (973, 553). South of y 612 it is unchanged.
- F002: new ledge-2 on the edge of the shelf before wall-3, from (1146, 1396) by (1149, 1410) to (1165, 1427), both ends open.
- Nothing else in the drawing changed. Both lines were checked against the heights, every 4 px, and in the preview.
- svgq.py lint still names the open ends of both ledges; they are open on purpose.

The rest of this report is about the whole drawing, as the last run left it.

There is""")
r=r.replace("- A ledge about 2 yalms high on the east side of the cave.","- A ledge about 2 yalms high on the east side of the cave, and one of 1.2 to 1.5 yalms at the inner side of the bend.")
r=r.replace(old,"- The rise on the outer side of the bend, at about (1094, 1434), has no line: up to 1.5 yalms over about 12 px, near 45 degrees and with no sharp edge in the heights. It is close to the limit of what people can walk up.")
open('out/report.md','w').write(r)
