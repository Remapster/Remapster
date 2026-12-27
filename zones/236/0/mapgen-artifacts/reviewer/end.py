import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['K-13']="square's south-east corner closed, nothing drawn past it"
d['summary']="Port Bastok reads at a glance: every exit is reached, and walls, levels, water and names follow the data and the game map. The three labels of the west side stand where the editors asked, with dots inside their gold shapes and leaders that keep apart. Nothing new needs a role."
d['remarks']={"decorator:labels-west-side":"followed: Air Travel Agency, Galvin's Travel Gear and Steaming Sheep / Restaurant have the ids, anchors, offsets, alignment and leader points given; each dot lies inside its gold shape, clear of its lines, and no leader crosses the river any more. The lines the long leaders cross are meant."}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
