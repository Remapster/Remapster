import json
p='out/labels.json'; r=open(p).read(); d=json.loads(r)
d['labels']=[l for l in d['labels'] if not l['id'].startswith('door.dynamis')]
d['labels']+=[
{"anchor":{"map":[1415,1042]},"id":"door.dynamis","label":{"align":"left","offset":[85,-25],"text":"Dynamis - Bastok","valign":"middle"},
 "leader":{"points":[[25,-25]],"shape":"straight","start":"dot"},
 "note":"feedback: dynamis-name; name as in the brief's table of exits. No room in the Mog Court, so it stands east of it with a leader","type":"door"},
{"anchor":{"map":[1124,1208]},"id":"door.dynamis_d","label":{"align":"center","offset":[-32,-89],"text":"Dynamis -\nBastok [D]","valign":"middle"},
 "leader":{"points":[[10,-10]],"shape":"straight","start":"dot","attach":"bottom"},
 "note":"feedback: dynamis-name; name as in the brief's table of exits. Wrapped, as one line does not fit between the steps and the stables. Dot 8 px east of the marker, clear of the steps","type":"door"}]
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+('\n' if r.endswith('\n') else ''))
