import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('channel-west-dry','channel-east-dry')]
for e in h:
    if e['id']=='no-labels':
        e['text']="labels.json is empty on purpose: the game map prints only its title, the four ways out in the brief are passages to map 27/2, which get no label (E-04), and no place is named."
t="Water, by the remark hollows-with-water: the channel and its two outlets are filled with rm-f-pond (S-03), up to the cartographer's lines, which are the edge; no second edge is drawn. This takes back the older handoff %s about a dry pit. The game map and the 3D view show no water here. The two square hatches are holes and stay brown."
h=[{"id":"channel-west-water","for":["reviewer"],"text":t%"channel-west-dry","applies_to":{"box":[874,862,930,930]}},
   {"id":"channel-east-water","for":["reviewer"],"text":t%"channel-east-dry","applies_to":{"box":[1118,1118,1174,1186]}}]+h
json.dump(h,open(p,'w'),indent=2)
