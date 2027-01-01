import json
p='out/labels.json'; d=json.load(open(p))
assert not any(l['id']=='region.nyzul-isle-stair' for l in d['labels'])
d['labels'].append({"id":"region.nyzul-isle-stair","type":"region","anchor":{"map":[1160,1036]},
 "label":{"text":"Nyzul\nIsle","offset":[0,0],"align":"center","valign":"middle"},
 "note":"feedback: nyzul-isle-at-the-stair; N-01; not on the game map. On two lines, as one line (123 px) does not fit between the walls at x 1100 and 1219; 9 px higher than the remark says, clear of the wall at y 1076."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,"a").write("\n")
