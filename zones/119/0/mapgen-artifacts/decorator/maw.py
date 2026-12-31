import json
p='out/labels.json'; d=json.load(open(p))
d['labels'].append({"id":"teleport.maw","type":"door","anchor":{"map":[1377,801]},"label":{"text":"Meriphataud Mountains [S]","offset":[28,0],"align":"left","valign":"middle"},"note":"brief: Exits, Meriphataud Mountains [S] (97), marker maw_present_left at (1377, 801); the game map prints no name here (N-02)"})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
