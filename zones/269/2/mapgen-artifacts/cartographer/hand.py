import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='no-exits']
h.append({"id":"no-exits","for":["decorator","reviewer"],"meant":True,"text":"The brief lists no exits or passages for this map, so the whole floor counts as one island. That is no mistake.","applies_to":{"box":[640,740,1340,1242]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
