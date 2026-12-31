import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='remnants-door-name']
h.append({"id":"remnants-door-exit","for":["reviewer"],"applies_to":{"box":[848,836,1200,1000]},
"text":"For F007 the door at (1024,960) has the exit label Zhayolm Remnants above the stair hall and a short arrow in the hall's north corridor, pointing at the door. The whole arrow stands before the door, on purpose: the opening is about 7 px wide between the ink and the arrowhead about 15, so an arrow through it would lie on the door's walls. The name is on the map twice, as F007 wants: place.zhayolm-remnants tells which map this is (F003), exit.zhayolm-remnants names the door."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
json.dump([{"id":"F007","reply":"fixed","text":"New exit label Zhayolm Remnants, centred above the stair hall between the grid lines y 832 and 960, clear of the walls and of the northwest chamber. Its arrow, about 27 px long, stands in the corridor just south of the door at (1024,960) and points north at it. It does not run through the opening, which is narrower than the arrowhead. place.zhayolm-remnants is unchanged.","changed":["exit.zhayolm-remnants"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('round r0 (regeneration)','round r1 (regeneration)').replace('## Remarks','## Findings\n- F007: fixed. The door at (1024, 960) has the exit label Zhayolm Remnants above the stair hall, and a short arrow before the door that points at it. The label at (1024, 384) stays.\n\n## Remarks (r0)')
i=r.index('- The door at (1024, 960) leads'); r=r[:i]+'- The arrow stands wholly before the door, as its head is wider than the opening. See remnants-door-exit in the handoff.\n- Other maps of the zone may have such a door to their Remnants without a name; I see only this map.\n'
open('out/report.md','w').write(r)
