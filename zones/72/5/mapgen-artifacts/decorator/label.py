import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='teleport-name.whitegate']+[{
 "id":"teleport-name.whitegate","type":"door","anchor":{"map":[1349,1088]},
 "label":{"text":"Aht Urhgan Whitegate","offset":[-35,92],"align":"left","valign":"middle"},
 "leader":{"points":[[-33,33]],"shape":"straight","start":"dot","attach":"top"},
 "note":"brief: Exits, Runic Portal to Aht Urhgan Whitegate (50) at (1351, 1061) and (1351, 1129), set by hand; N-02. The platform between them is the only one in the hall. The leader goes round the end of the ledge and crosses only the hall's south wall."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
