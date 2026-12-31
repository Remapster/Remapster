import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='teleport.stellar-fulcrum']
d['labels'].append({"id":"teleport.stellar-fulcrum","type":"door","anchor":{"map":[811,1237]},"label":{"text":"Stellar Fulcrum","offset":[0,52],"align":"center"},"note":"brief: table of exits, Stellar Fulcrum (179), F-10. The game map prints no name there; just under the chamber, near the platform (F006, N-02)"})
json.dump(d,open(p,'w'),indent=2, ensure_ascii=False)
