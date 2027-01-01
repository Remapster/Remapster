import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='exit.promyvion-vahzl']
d['labels'].append({"id":"exit.promyvion-vahzl","type":"exit","link":22,"anchor":{"map":[704,912]},
 "arrow":{"angle":-90,"gap":0,"length":44},
 "label":{"text":"Promyvion - Vahzl","offset":[-28,-20],"align":"right"},
 "note":"brief: table of exits, Promyvion - Vahzl (22), listed at (770, 1048), by hand and not exact; people walk out at the corridor's open end (704, 960), so the arrow starts where the way past it has faded out (F004)"})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
