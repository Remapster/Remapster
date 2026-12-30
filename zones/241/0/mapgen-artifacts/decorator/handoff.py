import json
p='out/handoff.json'
d=json.load(open(p))
d.append({"id":"farm-stairs-up-only","for":["reviewer"],"text":"The red arrow on the farm stairs points up, from the field to the deck, as farm-stairs-arrow asks: a low fence at the top stops people from the deck's side only. The fence has no line on purpose.","applies_to":{"box":[1050,720,1126,800]}})
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
