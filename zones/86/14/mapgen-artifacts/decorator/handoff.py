import json
p='out/handoff.json'
d=json.load(open(p))
for i,e in enumerate(d):
    if e['id']=='one-way-drops':
        d[i]={"id":"no-drop-arrows-done","for":["reviewer"],"applies_to":{"box":[944,970,1106,1012]},
        "text":"The ledges ledge-1 and ledge-2 have no red arrow on purpose: the remark no-drop-arrows took out drop-west and drop-east, and nothing takes their place. The ledges stay as the cartographer drew them. The new look of the red arrows (#334) therefore shows nowhere on this map."}
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
