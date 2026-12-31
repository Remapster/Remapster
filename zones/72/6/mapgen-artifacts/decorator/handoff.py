import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('drop-into-west-hall','platforms-not-on-game-map')]
h[:0]=[
{"id":"no-arrow-at-west-hall","for":["reviewer","cartographer"],"applies_to":{"box":[925,1000,970,1080]},
"text":"The ledge between the entrance hall and the west hall has no red arrow, on purpose: remark no-drop-west-hall says nobody can drop there, and stops.geojson has an unseen wall along the whole ledge that stops people both ways. The ledge line stays without a gap. This replaces what my earlier handoff and the cartographer's sunken-hall-ledge say about people dropping down."},
{"id":"platforms-not-on-game-map","for":["reviewer"],"applies_to":{"box":[944,970,994,1036]},
"text":"The two teleporter platforms are the stencil teleporter-aht-urhgan at 20 px instead of its own 24 px, as remark platform-stencil asks. They are in the data and not on the game map. The blue-grey disc belongs to the stencil and is no water; findings F001 and F002 were about the older drawing."}]
json.dump(h,open(p,'w'),indent=2);open(p,'a').write('\n')
