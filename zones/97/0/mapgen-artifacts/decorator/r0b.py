import json
W=lambda p,d:json.dump(d,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
W('out/replies.json',[{"id":"F003","reply":"fixed","text":"spine.way.west and spine.way.east are taken out whole, as your later ruling on this finding and the remark spine-way-ticks-out ask; so no dashes are left inside the Spine either. The chain and the ramp's lines are as they were. In the new preview the ground north of the Spine is plain, and nothing else changed. svgq.py reach finds all six exits reachable and reports nothing at this ramp.","changed":["spine.way.west","spine.way.east"]}])
p='out/handoff.json';h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='spine-way': e.pop('meant',None)
W(p,h)
open('out/report.md','a',encoding='utf-8').write('''
## Regeneration run, round r0
- spine-way-ticks-out and F003: both dashed lines of the way under Drogaroga's Spine at I-8 are taken out. The chain and the ramp's lines are untouched. This replaces what round r1 above says on F002.
- The handoff spine-way now says that only the links show there, as L-06 wants.
- Nothing else changed; what came over from the original stays. All 8 labels are clear and all six exits can be reached.
- Still unsure of: the points listed above under "Unsure of". Nothing new.
''')
