import json
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if 'riverne' in l['id']: l['label']['offset'][0]=-385
new=[
{"id":"door.qufim-island","type":"door","anchor":{"map":[847,893]},"label":{"text":"Qufim Island","offset":[2,42],"align":"center","valign":"middle"},
 "note":"brief: exits, teleport to Qufim Island (126) at (847, 893), the swirling vortex; named by N-02"},
{"id":"door.escha-ruaun","type":"door","anchor":{"map":[897,640]},"label":{"text":"Escha -\nRu'Aun","offset":[-122,10],"align":"center","valign":"middle"},
 "leader":{"shape":"straight","start":"dot"},
 "note":"brief: exits, teleport to Escha - Ru'Aun (289) at (899, 620), the undulating confluence; named by N-02. In two lines with a leader, since no box fits in the narrow valley; the dot stands on the floor just south of the marker"}]
ids={n['id'] for n in new}
L['labels']=[l for l in L['labels'] if l['id'] not in ids]+new
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
