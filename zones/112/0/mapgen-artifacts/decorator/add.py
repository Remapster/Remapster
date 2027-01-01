import json
p='out/labels.json'; d=json.load(open(p,encoding='utf-8'))
d['labels'].append({"anchor":{"map":[1318,1178]},"id":"teleport.dynamis-xarcabard","label":{"align":"left","offset":[-14,-36],"text":"Dynamis - Xarcabard","valign":"middle"},"leader":{"points":[],"shape":"straight","start":"dot"},"note":"brief: table of exits, Dynamis - Xarcabard (135) at (1322, 1178), set by hand; the game map prints no name here (N-02, F012)","type":"door"})
open(p,'w',encoding='utf-8').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
