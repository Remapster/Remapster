import json
p='out/handoff.json'; d=json.load(open(p,encoding='utf-8'))
for e in d:
    if e['id']=='labels-as-before':
        e['text']=e['text'].replace('All eleven labels and their leaders stand','The eleven labels the remark names, with their leaders, stand')
d=[e for e in d if e['id'] not in('yahse-exit-red','ferry-exit-wall')]
d+=[{"id":"yahse-exit-red","for":["reviewer"],"feature":None,"applies_to":{"box":[764,440,964,610]},
"text":"NOT DONE, needs an editor: the remark yahse-exit-red (Bev) asks for label.exit.field in place of label.exit.city on exit.yahse-hunting-grounds. The label has by_hand, so it is an editor's: svgq.py label set refuses any change to it, and mg puts back what the decorator changes. It is left as it was. The remark is right by the style guide: zone 260 is an outdoor zone, and an exit to a World or Dungeon zone has a red label on a City map. To do, by an editor or whoever may change labels set by hand: in labels.json set style to label.exit.field on this label, and nothing else. With look.size 0.8 kept, the lettering then goes from 38.4 px to 33.6 px, as the red exit type is 42 px and the dark one 48 px."},
{"id":"ferry-exit-wall","for":["cartographer","reviewer"],"applies_to":{"box":[926,600,982,636]},
"text":"To check: the ferry landing is closed by a wall line on its north side at y 605, from x 928 to 979, though the exit to Yahse Hunting Grounds now stands there with its arrow going north from (953,592). The style guide leaves the wall open at an exit. The data has no zone line here and calls this floor out of reach, so it may be meant."}]
for e in d: e.pop('feature',None)
json.dump(d,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
