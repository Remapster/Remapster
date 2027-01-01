import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='teleport-arrival-only']
h.append({"id":"teleport-arrival-only","for":["reviewer"],"text":"No name stands beside the teleport from Cirdas Caverns on purpose: the remark teleport-name says people only arrive there, and N-02 gives places of arrival none. It answers the question in ticket-2026-12-31. Both remarks put the spot at (1065,1469), H-11; in features.geojson and the brief the marker (zone_to_2, set by hand, not exact) is at (1152,1388), I-11, and is marked as arrival only. No other teleport marker to another zone is in the data, so they are taken for the same one. Neither spot has a name.","applies_to":{"box":[1040,1364,1176,1494]}})
json.dump(h,open(p,'w'),indent=2)
