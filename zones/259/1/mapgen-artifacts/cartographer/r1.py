import json
p='out/drawing.svg'; s=open(p).read()
old='<path id="ledge-tfe737" class="rm-s-wall_built" data-layer="walls" d="M1592,1361 L1623,1361 L1623,1385 L1689,1385 L1689,1361 L1717,1361 L1717,1343 L1689,1343 L1689,1319 L1623,1319 L1623,1343 L1592,1343"/>'
assert s.count(old)==1 and 'id="floor-4"' not in s
W='class="rm-s-wall_built" data-layer="walls"'
s=s.replace(old,f'<path id="ledge-tfe737" {W} d="M1592,1343 L1623,1343 L1623,1319 L1689,1319 L1689,1343 L1717,1343"/>\n<path id="ledge-tfe737.1" {W} d="M1592,1361 L1623,1361 L1623,1385 L1689,1385 L1689,1361 L1717,1361"/>')
g='<g id="south-east-chamber" data-name="South-East Chamber">\n'; assert g in s
s=s.replace(g,g+'<path id="floor-4" class="rm-f-floor_built" data-layer="context" d="M1717,1343 L1753,1343 L1753,1361 L1717,1361 Z"/>\n')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
i=[k for k,e in enumerate(h) if e['id']=='door-77s-closed'][0]
h[i]={"id":"passage-77s","for":["decorator","reviewer"],"text":"New in r1 (F001): the walkway at door _77s is a passage to 259/15, left open and running on 36 px. The brief's passage table does not list it, and the game map closes it with a thin line. In 3D the walkway goes on into map 15. This replaces door-77s-closed of r0, which was wrong. The game map draws no thick bar here, unlike at the ways to 259/2 and 259/8.","applies_to":{"box":[1704,1328,1760,1376]}}
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The end is open between y 1343 and 1361, and 36 px of floor run on in context (floor-4), as at the two other passages. I confirmed with mg view --of 15 that the walkway goes on in map 15. In r0 I had looked only at maps 2 to 8, so my note that no other map has it was wrong; the handoff is corrected.","changed":["ledge-tfe737","ledge-tfe737.1","floor-4"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
a=r.index('- Door _77s is closed'); b=r.index('- The game map bars')
r=r[:a]+r[b:]
r=r.replace('# Report, cartographer, 259/1, round r0\n\nThere were no remarks and no findings.','# Report, cartographer, 259/1, round r1\n\n**F001, fixed.** The walkway at door _77s is open and runs on 36 px towards 259/15. In r0 I closed it and wrote that no other map of the zone has the walkway beyond. That was wrong: I had looked only at maps 2 to 8. The view of map 15 shows it. The game map closes the way with a thin line; the drawing differs there on purpose. The passage is still missing from the brief\'s table.\n\nThere were no remarks. Nothing else in the drawing changed since r0.')
r=r.replace('past the passages to 259/2 and 259/8.','past the passages to 259/2, 259/8 and 259/15.').replace('bars the ends of both passages.','bars the ends of the passages to 259/2 and 259/8.')
open(p,'w').write(r)
