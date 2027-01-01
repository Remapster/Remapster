import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='moat-at-bridge']
d.append({"id":"moat-at-bridge","for":["reviewer"],"text":"Meant, after feedback:residential-bridge: the moat's water still ends at its line at 1510,1187, and the notches on both sides of the bridge to the Residential Area have no water. The decor and the labels there are unchanged.","applies_to":{"box":[1470,1172,1546,1246]}})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
