import json
d=json.load(open('scratch/labels.full.json'))
for l in d['labels']:
    if l['id'] in ('exit.zone_line:z27a','exit.zone_line:z27c','exit.zone_line:z27g'): l['label']['text']=' '; l.pop('arrow',None)
json.dump(d,open('out/labels.json','w'))
