import json
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='teleport-names']
d.append({"id":"platform-names","for":["reviewer"],"applies_to":{"box":[676,706,1528,1344]},
"text":"The remark platform-names asks for Lower Delkfutt's Tower beside each of the three platforms, so the name stands there three times, type door, without arrows. It does not fit in the halls: each stands just outside on two lines, with a leader whose dot is in the middle of the platform. Each leader crosses the platform's edge and the hall's wall, no more. The points of the brief's exits table lie off the floor and are not used."})
json.dump(d,open(p,'w'),indent=1)
