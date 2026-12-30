import json
p="out/handoff.json";h=[e for e in json.load(open(p)) if e["id"] not in("strip-south","climbs-drawn")]
h.append({"id":"climbs-drawn","for":["reviewer"],"applies_to":{"box":[520,660,1610,1520]},"text":"Twelve red two-way arrows stand at the climbing places, with the positions, turns and sizes the remark climbs-two-way-arrows gives. The one in G-7 (864,838) crosses no line on purpose: the remark says none is drawn at that edge and none is to be added. It is at size 0.3, the smallest allowed. No one-way arrow is drawn: stops.geojson has no drop on this map."})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
