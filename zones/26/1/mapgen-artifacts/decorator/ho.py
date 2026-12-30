import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-labels':
        e['text']="labels.json is empty on purpose: the game map prints no names apart from its title, the brief lists no exit to another zone, and no file here names a place on this map (N-01). The way at the foot of the shaft stairs, for which passage-foot asks a label, is a passage to 26/2 and 26/3, and passages get none (E-04); the marker map_b stands there. The southwest way is shut by a gate with no exit behind it, so it has no name and no arrow."
json.dump(d,open(p,'w'),indent=2)
