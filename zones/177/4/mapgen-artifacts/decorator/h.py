import json
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"hall-pillars-left-out","for":["reviewer"],"text":"The six round pillars of the main hall are left out on purpose: the game map draws none and the walkable data runs on through them. In 3D they are large, so they could be added as landmarks if the editors want them.","applies_to":{"box":[856,908,936,1012]}})
json.dump(h,open(p,'w'),indent=1)
