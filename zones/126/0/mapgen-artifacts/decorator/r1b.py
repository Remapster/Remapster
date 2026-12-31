import json
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id'].startswith('teleport.undul'):
        l['label']['offset']=[59,82]; l['leader']['points']=[[42,55]]
j['labels']=[l for l in j['labels'] if l['id']!='place.outpost']+[{"id":"place.outpost","type":"region","anchor":{"map":[828,786]},"label":{"text":"Outpost","offset":[57,-18],"align":"center","valign":"middle"},"note":"brief: marker outpost at (828, 786), no name on the game map (N-02). One type smaller than building: between the two buttresses and the plateau's wall the field is too narrow for that"}]
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
