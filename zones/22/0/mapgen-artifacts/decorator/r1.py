import json,sys
p='out/labels.json';L=json.load(open(p))
L['labels']=[l for l in L['labels'] if l['id']!='teleport-out.psoxja']
ox,oy,al=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
L['labels'].append({"id":"teleport-out.psoxja","type":"door","anchor":{"map":[1023,1152]},"label":{"text":"Pso'Xja","offset":[ox,oy],"align":al,"valign":"middle"},"note":"brief: table of exits, Pso'Xja (9) at (1023, 1152), set by hand, not exact; a teleport to another zone (N-02), so no arrow"})
json.dump(L,open(p,'w'),indent=2)
