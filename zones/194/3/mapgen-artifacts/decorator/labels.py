import json
p="out/labels.json";d=json.load(open(p));l=d["labels"][0]
l["arrow"]={"angle":270.0,"gap":80,"length":84}
l["label"]={"text":"East Sarutabaruta","align":"left","valign":"middle","offset":[40,-142]}
l["note"]="gamemap: printed at (1436, 863); the arrow goes north from the end of the drawn stairs, as on the game map"
json.dump(d,open(p,"w"),indent=2)
