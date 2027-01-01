import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='teleporters-to-72':
        e['text']="The two names Alzadaal Undersea Ruins (N-02), one at each side teleporter, are in labels.json as mg placed them, with the ids teleport.teleporter:72 and teleport.teleporter:72-2. The preview shows each once. The game map does not print them. The south platform and the two in the hall have no name, as the brief lists no way to another zone there."
    if e['id']=='no-one-way-at-ledge':
        e['text']="No red arrow at the ledge at y 996, and none is needed: stops.geojson has an unseen wall there, and along the sides and end of the walkway, that stops people both ways. So nobody drops into the low curved end or the shaft. This agrees with F002 and W-12."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
