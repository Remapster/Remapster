import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='teleporters-to-72':
        e['applies_to']={"box":[660,1095,1390,1195]}
        e['text']="labels.json is empty on purpose. The two names Alzadaal Undersea Ruins (N-02), one at each side teleporter, come from the list names in exits.json and compose draws them: teleport.teleporter:72 and teleport.teleporter:72-2. The game map prints no name but the title. The south platform and the two in the hall have no name, as the brief lists no way to another zone there."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"teleport.72.west and teleport.72.east are out of labels.json, which is empty again. In the new preview each side has exactly one name, the one from exits.json. The handoff teleporters-to-72 now says where the names come from.","changed":["teleport.72.west","teleport.72.east"]}],open('out/replies.json','w'),indent=2)
