import json,sys
v=sys.argv[1]
d=json.load(open('scratch/labels.base.json'))
L={"west":{"align":"right","offset":[-24,24],"text":"Aht Urhgan\nWhitegate","valign":"middle"},
"west2":{"align":"right","offset":[-26,24],"text":"Aht Urhgan\nWhitegate","valign":"middle"},
"east":{"align":"left","offset":[42,13],"text":"Aht Urhgan Whitegate","valign":"middle"}}[v]
d["labels"].append({"id":"teleport.aht-urhgan-whitegate","type":"door","anchor":{"map":[1016,1352]},"label":L,"note":"brief: exits table, Aht Urhgan Whitegate (50), Runic Portal at (1016, 1352); asked for by feedback: whitegate-name; not on the game map"})
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False);open('out/labels.json','a').write('\n')
