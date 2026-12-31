import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='west-end-no-stairs']
d.append({"id":"west-end-no-stairs","for":["reviewer"],"meant":True,"applies_to":{"box":[536,752,584,784]},
"text":"Known difference from the game map, by the remark west-stairs-out: the west corridor ends at the wall at x 576. The small box the game map draws from x 576 to x 544, and the steps the texture shows there, are left out on purpose, with no name and no arrow."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
