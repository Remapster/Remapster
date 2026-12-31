import json
p='out/handoff.json'
h=json.load(open(p))
keep=[e for e in h if e['id'] not in('no-names','teleporters-to-72')]
keep.insert(0,{"id":"teleporters-to-72","for":["reviewer"],"applies_to":{"box":[760,1092,1288,1152]},
"text":"Two new names, Alzadaal Undersea Ruins, type door, beside the west and east chambers: teleport.72.west and teleport.72.east. The brief's table of exits lists the teleporters there as ways to zone 72, and N-02 (2026-12-30) gives a teleport to another zone that zone's name. No remark asked for them and the game map prints none. The places in the brief are set by hand and not exact; I take the platform in the middle of each chamber for the teleporter. The south platform and the two in the hall have no name, as the brief lists no way to another zone there. If the zone's other maps leave such names out, these should go too (Z-01); I cannot see those maps."})
json.dump(keep,open(p,'w'),indent=2,ensure_ascii=False)
