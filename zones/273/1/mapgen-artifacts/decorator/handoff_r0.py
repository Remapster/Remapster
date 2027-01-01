import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-arrow-hall':
        e['text']="No red arrow at the rock bridge over the middle hall, and this is meant. stops.geojson has unseen walls along most of both sides of the bridge, at its height, that stop people both ways. Only short gaps at the outer corners are left; whether people can drop there is not tried in the game. The cartographer's handoff one-way-hall says the same."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
