import json,re
ids=re.findall(r'id="(gate-[^"]*)"',open('out/decor.svg').read())
json.dump([{"id":"F002","reply":"fixed","text":"All eight gates named now have the bar: one piece on each side of the way, 39 by 8 px, rm-f-paper rm-s-building on landmarks, centred on the gate line, with the way between them open. The ninth gate, (832, 713), is not in the finding and has none: the game map draws only a thin line there, no thick bar. The drawings of the other maps are not in this folder, so the size and classes are from the finding's text.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('gate-bars','gate-house-strips')]
h.append({"id":"gate-bars","for":["reviewer"],"text":"The bars at the eight gates lie on the end walls of the canals on purpose, so decor-check lists all 16 pieces. The way between them is open. The gate at (832, 713) has no bar, as the game map draws only a thin line there.","applies_to":{"sub_area":"passages"}})
json.dump(h,open('out/handoff.json','w'),indent=1)
