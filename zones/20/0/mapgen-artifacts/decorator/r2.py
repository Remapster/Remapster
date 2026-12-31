import json
L=json.load(open('out/labels.json')); e=next(l for l in L['labels'] if l['id']=='teleport-hall-of-transferrence')
e['leader']={"points":[],"shape":"straight","attach":"right","start":"dot"}
json.dump(L,open('out/labels.json','w'),indent=2)
