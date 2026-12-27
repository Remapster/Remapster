import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='parade-kerbs']
h.append({"id":"labels-as-sketched","for":["reviewer"],"text":"Meant, after feedback:labels-after-sketch: Drawbridge lies on grid line x 1216, Parade Ground lies over kerbs and stair lines, and the leader of Carpenters' Landing crosses the stairs and the water. The dots of rooms 350, 351 and 353 stand in the middle of the drawn room, a few px off the reached floor (behind a counter), as the same remark gives them.","applies_to":{"box":[790,320,1330,1200]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
