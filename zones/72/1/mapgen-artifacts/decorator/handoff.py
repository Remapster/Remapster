import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('platforms-no-water','one-way-slanted')]
h=[{"id":"platforms-stencil","for":["reviewer"],"applies_to":{"box":[968,1028,1084,1138]},
"text":"The three teleporter platforms are the stencil teleporter-aht-urhgan at 20 px instead of its own 24, as the remark platform-stencil asks. Their blue-grey disc belongs to the stencil and is no water. The game map draws neither them nor the four large pillars, which are added because people find their way by them."},
{"id":"no-arrow-at-ledge","for":["reviewer"],"applies_to":{"box":[960,1076,1088,1160]},
"text":"No red arrow at the drop to the south terrace, on purpose: the remark no-drop-low-hall says nobody can drop there, and stops.geojson has an unseen wall along the whole ledge. F004 is withdrawn. Older notes in the brief (south-ledge, south-terrace-drop) still speak of a possible drop or count the terrace as reached; that is out of date."},
{"id":"terrace-out-of-reach","for":["cartographer","reviewer"],"applies_to":{"box":[957,1116,1091,1180]},
"text":"To decide: as nobody can drop down, the south terrace is out of reach, also in reachable.geojson, yet its outer walls and pillars have full lines. F-03 asks for paler lines round a part nobody can reach. The ledge itself borders floor people walk on and stays full, without a gap (no-drop-low-hall)."}]+h
h.append({"id":"remnants-door-name","for":["reviewer"],"applies_to":{"box":[1008,940,1060,980]},
"text":"To decide: the brief lists an exit to Zhayolm Remnants (73) at the door at (1024,960), without an id. By E-04 and N-02 it could have a name of its own there. I added none: the same name already stands at (1024,384), where the game map prints it, and it would then be on the map twice. The other maps of the zone should be treated alike."})
for e in h:
  if e['id']=='name-under-title': e['text']="Zhayolm Remnants is a label at (1024, 384), for F003. If the title ever gets the same line, the name would stand there twice: then take one away."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
