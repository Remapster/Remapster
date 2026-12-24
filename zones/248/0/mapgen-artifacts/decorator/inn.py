import json
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='inn.shepherds-muster':
        l['anchor']['map']=[1210,1114]; l['label']['offset']=[174,-120]; l['leader']['points']=[[120,-120]]
json.dump(d,open(p,'w'),indent=1)
