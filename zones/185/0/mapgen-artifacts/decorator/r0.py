import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id'] not in('door.dynamis','door.dynamis-d')]
d['labels'].append({"anchor":{"map":[1655,619]},"id":"door.southern-sandoria",
 "label":{"align":"left","offset":[82,-15],"text":"Southern San d'Oria","valign":"middle"},
 "leader":{"attach":"left","points":[],"shape":"straight","start":"dot"},
 "note":"brief: exits, Southern San d'Oria (230) at (1632, 601), set by hand, not exact; the dot stands on clear floor beside the tree that covers that spot","type":"door"})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
