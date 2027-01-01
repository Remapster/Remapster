import json
p='out/handoff.json'
d=json.load(open(p))
d=[e for e in d if e['id']!='only-g9-drops']
d.append({"id":"only-g9-drops","for":["reviewer"],"text":"Only the south-west passage has a red arrow. In 3D, with the whole zone shown, the floor runs on without a ledge through the other five passages (west, north-west, north, east, south). The one line in stops.geojson, near (1062,1075), is half a yalm long and lies on the rubble at the foot of the wall, so it has no arrow."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
